import asyncio
import base64
import json
import sys
import websockets
import ssl
from dotenv import load_dotenv
import os
import pymysql 
import deepgram_config

load_dotenv()

def execute_query(query):
    try:
        connection = pymysql.connect(
            host="localhost",
            user="root",
            password="",
            database="doctor_details"
        )
        with connection.cursor() as cursor:
            cursor.execute(query)
            connection.commit()
            print("Query executed successfully")
    except Exception as e:
        print(f"Error: {e}")
    finally:
        connection.close()
        print("MySQL connection is closed")

def sts_connect():
    sts_ws = websockets.connect(
    "wss://agent.deepgram.com/agent", subprotocols=["token", os.getenv("DEEPGRAM_API_KEY")]
    )
    print(sts_ws)

    return sts_ws


async def get_name(sts_ws,params,**extra):
    print(params,extra)
    name = params.get("name")
    print(name)
    if name:
        await execute_query(f"INSERT INTO doctors (name) VALUES ('{name}')")
    return "done"


async def twilio_handler(twilio_ws):
    audio_queue = asyncio.Queue()
    streamsid_queue = asyncio.Queue()

    async with sts_connect() as sts_ws:
        config_message = deepgram_config.config_message

        await sts_ws.send(json.dumps(config_message))

        async def sts_sender(sts_ws):
            print("sts_sender started")
            while True:
                chunk = await audio_queue.get()
                # print("chunk received",chunk)
                await sts_ws.send(chunk)

        async def sts_receiver(sts_ws):
            print("sts_receiver started")
            
            # we will wait until the twilio ws connection figures out the streamsid
            streamsid = await streamsid_queue.get()
            # for each sts result received, forward it on to the call
            async for message in sts_ws:
                # print(message,type(message))
                if type(message) is str:
                    message_json = json.loads(message)
                    # print(message)
                    # handle barge-in
                    decoded = json.loads(message)
                    if decoded.get('content',None):
                        if decoded['type'] == "ConversationText":
                            if decoded['role']=="user":
                                print("user -> ",decoded['content']) ## User recevive


                            elif decoded['role']=="assistant":
                                print("bot -> ",decoded['content']) ## Bot sent 

                            
                        # with open('user_data.txt', 'a') as f:
                        #     json.dump(decoded['content'], f)
                        
                                    
                    # if decoded['type'] == "ConversationText":
                    #     print(decoded['content'])

                    if decoded['type'] == 'UserStartedSpeaking':
                        clear_message = {
                            "event": "clear",
                            "streamSid": streamsid
                        }
                        await twilio_ws.send(json.dumps(clear_message))
                    elif decoded['type'] == "FunctionCallRequest":
                            function_name = message_json.get("function_name")
                            function_call_id = message_json.get("function_call_id")
                            parameters = message_json.get("input", {})

                            print(f"Function call received: {function_name}")
                            print(f"Parameters: {parameters}")

                            
                            try:
                                func = deepgram_config.FUNCTION_MAP.get(function_name)
                                if not func:
                                    raise ValueError(f"Function {function_name} not found")

                                # Special handling for functions that need websocket
                                if function_name in deepgram_config.FUNCTION_MAP.keys():
                                    # print("function received,",function_name)
                                    if function_name == "book_appointment":
                                        result = await func(parameters)
                                        response = {
                                            "type": "FunctionCallResponse",
                                            "function_call_id": function_call_id,
                                            "output": json.dumps(result)
                                        }
                                        await sts_ws.send(json.dumps(response))
                                        continue
                                    elif function_name == "cancel_bookings":
                                        result = await func(parameters)
                                        response = {
                                            "type": "FunctionCallResponse",
                                            "function_call_id": function_call_id,
                                            "output": json.dumps(result)
                                        }
                                        await sts_ws.send(json.dumps(response))
                                        continue
                                    elif function_name == "agent_filer":
                                        result = await func(parameters)
                                        print(function_name)
                                        # if function_name == "book_appointment":
                                        # Extract messages
                                        inject_message = result["inject_message"]
                                        function_response = result["function_response"]

                                        # First send the function response
                                        response = {
                                            "type": "FunctionCallResponse",
                                            "function_call_id": function_call_id,
                                            "output": json.dumps(function_response)
                                        }
                                        await sts_ws.send(json.dumps(response))

                                        # Update the last function response time
                                        # Then just inject the message and continue
                                        await sts_ws.send(json.dumps(inject_message))
                                        continue
                                    """
                                    elif function_name == "end_call":
                                            # Extract messages
                                            inject_message = result["inject_message"]
                                            function_response = result["function_response"]
                                            close_message = result["close_message"]

                                            # First send the function response
                                            response = {
                                                "type": "FunctionCallResponse",
                                                "function_call_id": function_call_id,
                                                "output": json.dumps(function_response)
                                            }
                                            await sts_ws.send(json.dumps(response))
                                            # logger.info(f"Function response sent: {json.dumps(function_response)}")
                                            print(f"Function response sent: {json.dumps(function_response)}")
                                            # Update the last function response time
                                            last_function_response_time = time.time()

                                            # Then wait for farewell sequence to complete
                                            await asyncio.sleep(2)
                                            break
                                    """
                            except Exception as e:
                                print(e)


                    continue

                # print(type(message))
                with open("last_sent","wb") as f:
                    f.write(message)
                raw_mulaw = message
                

                # construct a Twilio media message with the raw mulaw (see https://www.twilio.com/docs/voice/twiml/stream#websocket-messages---to-twilio)
                media_message = {
                    "event": "media",
                    "streamSid": streamsid,
                    "media": {"payload": base64.b64encode(raw_mulaw).decode("ascii")},
                }

                # send the TTS audio to the attached phonecall
                await twilio_ws.send(json.dumps(media_message))

        async def twilio_receiver(twilio_ws):
            print("twilio_receiver started")
            # twilio sends audio data as 160 byte messages containing 20ms of audio each
            # we will buffer 20 twilio messages corresponding to 0.4 seconds of audio to improve throughput performance
            BUFFER_SIZE = 20 * 160

            inbuffer = bytearray(b"")
            async for message in twilio_ws:
                try:
                    data = json.loads(message)
                    if data["event"] == "start":
                        print("got our streamsid")
                        start = data["start"]
                        streamsid = start["streamSid"]
                        streamsid_queue.put_nowait(streamsid)
                    if data["event"] == "connected":
                        continue
                    if data["event"] == "media":
                        media = data["media"]
                        chunk = base64.b64decode(media["payload"])
                        if media["track"] == "inbound":
                            inbuffer.extend(chunk)
                    if data["event"] == "stop":
                        break

                    # check if our buffer is ready to send to our audio_queue (and, thus, then to sts)
                    while len(inbuffer) >= BUFFER_SIZE:
                        chunk = inbuffer[:BUFFER_SIZE]
                        audio_queue.put_nowait(chunk)
                        inbuffer = inbuffer[BUFFER_SIZE:]
                except Exception as e:
                    print(e)
                    break

        # the async for loop will end if the ws connection from twilio dies
        # and if this happens, we should forward an some kind of message to sts
        # to signal sts to send back remaining messages before closing(?)
        # audio_queue.put_nowait(b'')

        await asyncio.wait(
            [
                asyncio.ensure_future(sts_sender(sts_ws)),
                asyncio.ensure_future(sts_receiver(sts_ws)),
                asyncio.ensure_future(twilio_receiver(twilio_ws)),
            ]
        )

        await twilio_ws.close()


async def router(websocket, path):
    print(f"Incoming connection on path: {path}")
    if path == "/twilio":
        print("Starting Twilio handler")
        await twilio_handler(websocket)

def main():
    # use this if using ssl
    # ssl_context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
    # ssl_context.load_cert_chain('cert.pem', 'key.pem')
    # server = websockets.serve(router, '0.0.0.0', 443, ssl=ssl_context)

    # use this if not using ssl
    server = websockets.serve(router, "localhost", 5000)
    print("Server starting on wss://localhost:5000")

    asyncio.get_event_loop().run_until_complete(server)
    asyncio.get_event_loop().run_forever()


if __name__ == "__main__":
    sys.exit(main() or 0)