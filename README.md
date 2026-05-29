# Ford Service Data Platform - Team A

## Project Overview

This project builds an end-to-end data engineering pipeline for Team A: Customer & Vehicle Service Booking System.

The pipeline extracts customer, vehicle, service center, booking channel, and booking request data from MySQL, stores raw data in AWS S3 Bronze, processes it using PySpark, loads it into Snowflake, transforms it using dbt, and visualizes KPIs in Power BI.

## Team A Scope

Datasets included:

- customers
- vehicles
- service_centers
- booking_channels
- booking_requests

## Tech Stack

- VS Code
- GitHub
- MySQL
- AWS S3
- PySpark in Google Colab
- Snowflake
- dbt
- Airflow
- Great Expectations
- Power BI
- GitHub Actions

## Pipeline Flow

MySQL → Python → AWS S3 Bronze → PySpark → AWS S3 Silver → Snowflake → dbt → Power BI