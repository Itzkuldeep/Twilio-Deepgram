CREATE DATABASE IF NOT EXISTS doctor_details;

USE doctor_details;

CREATE TABLE IF NOT EXISTS doctors (
    ID int(11) NOT NULL AUTO_INCREMENT,
    Name varchar(255) DEFAULT NULL,
    Hospital_Name varchar(255) DEFAULT NULL,
    Availability_Time varchar(50) DEFAULT NULL,
    Availability_Days varchar(50) DEFAULT NULL,
    Contact_Number varchar(20) DEFAULT NULL,
    PRIMARY KEY (ID)
);