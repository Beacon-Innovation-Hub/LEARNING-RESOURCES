

<!-- professional:df006 -->

## DF006 — ETL processes and data pipelines

## 1. Introduction to ETL

ETL stands for Extract, Transform and Load. It describes a process used to move data from different sources into a destination where it can be stored and analysed.



**etl diagram — static default state**



![Process flow](diagrams/etl-diagram-1.svg)



### Real-life example

A supermarket has a sales CSV file, an inventory database and a JSON file containing supplier information.

An ETL pipeline combines and prepares this information so management can analyse sales and stock availability.

## 2. ETL versus ELT

| ETL | ELT |
|---|---|
| Extract, Transform, Load | Extract, Load, Transform |
| Transformation occurs before loading into the target | Transformation occurs within the target environment |
| Useful when data requires preparation before storage | Common in modern analytical data platforms |

Students will also learn about batch processing, streaming data, APIs, incremental loading, scheduling and pipeline monitoring.

## 3. Interactive simulation — Pipeline Operations



**BIH ETL Pipeline — static default state**



Inputs: stage: 0.

| Stage | Status |
| --- | --- |
| Extract | Awaiting execution |
| Transform | Awaiting execution |
| Load | Awaiting execution |



Ready



## 4. Building an ETL pipeline using Python

~~~python
import pandas as pd
import sqlite3

## Extract
df = pd.read_csv("sales.csv")

## Transform
df = df.drop_duplicates()

df["revenue"] = (
    df["quantity"] * df["unit_price"]
)

df = df[df["quantity"] > 0]

## Load
with sqlite3.connect("analytics.db") as connection:
    df.to_sql(
        "sales",
        connection,
        if_exists="append",
        index=False
    )
~~~

This is an introductory example. Production pipelines will additionally require transaction handling, logging, unique identifiers and safeguards against duplicate loading when a job is repeated.

### Proposed practical laboratories

| Lab | Practical activity |
|---|---|
| DF006-L01 | Extract information from CSV, JSON and XML |
| DF006-L02 | Build a Python data transformation pipeline |
| DF006-L03 | Develop a logged ETL pipeline with a database destination |

### Additional teaching and visual examples

## DF006 — ETL and data engineering

### Visual 17 — Extracting data from real-world sources



**ingestion — static default state**



![Data ingestion](diagrams/ingestion-2.svg)



### Visual 18 — Batch versus stream processing



**batch stream — static default state**



###### Batch processing



![Teaching diagram](diagrams/batch-stream-3.svg)


Records accumulate and are processed together at scheduled intervals.

###### Stream processing



![Teaching diagram](diagrams/batch-stream-4.svg)


Records are processed continuously or in small groups as they arrive.



### Real-life approximation — Sensor data volumes

A manufacturing plant has 200 temperature sensors. Each sensor sends one 100-byte measurement every second.



$$
200\times100=20000\text{ bytes/s}
$$





$$
20000\times86400=1.728\times10^9
$$



The system generates approximately **1.728 GB of raw payload data per day**, using decimal storage units.



**IoT data pipeline capacity estimator — static default state**



Inputs: count: 200; freq: 1.

Daily data volume **1.73 GB**

30-day data volume **51.84 GB**

Estimates exclude metadata, networking overhead, indexes, compression and replication.



This links Data Engineering with networking, IoT, DevOps and infrastructure planning.

#### Reliable incremental pipelines

A pipeline separates extraction, validation, transformation and loading. A watermark tracks which source events have been processed, but late records and retries must be considered. Idempotent writes and stable event identities prevent accidental duplicate insertion.

Store a rejected-record audit trail and checkpoint only after a successful committed load. Test a retry and an out-of-order event before trusting an incremental pipeline.

<!-- professional:df008 -->

## DF008 — Cloud data environments

## 1. Introduction to cloud computing

Cloud computing refers to the delivery of computing resources such as servers, storage, databases, networking and software over a network, commonly the internet.

Instead of purchasing and maintaining all its own physical servers, an organisation can obtain computing resources from a cloud provider.



**cloud — static default state**



![Cloud data environment](diagrams/cloud-5.svg)



## 2. Cloud service models

| Model | Description | Example |
|---|---|---|
| IaaS | Access to virtual computing infrastructure | Virtual machines |
| PaaS | Managed platform for developing applications | Managed application hosting |
| SaaS | Complete software delivered as a service | Online business applications |

Students will also explore public, private and hybrid clouds, together with the shared responsibility model.

## 3. Modern data storage architectures

| Architecture | Purpose |
|---|---|
| Operational database | Supports everyday transactions |
| Data warehouse | Supports structured analytical workloads |
| Data lake | Stores large volumes of data in varied formats |
| Data lakehouse | Combines lake-style storage with warehouse-like management and analytics |
| Data mart | Supports a particular business unit or analytical function |



**storage architectures — static default state**



![Warehouse](diagrams/storage-architectures-6.svg)

**Warehouse**
Organised analytical data



![Data lake](diagrams/storage-architectures-7.svg)

**Data lake**
Data in varied formats



![Lakehouse](diagrams/storage-architectures-8.svg)

**Lakehouse**
Combined capabilities



## 4. Interactive simulation — Cloud Storage Selector



**Select an organisational requirement — static default state**



Inputs: scenario: media.

A university storing lecture videos, photographs and raw datasets

**Object storage / Data lake**

Suitable for large volumes of files and varied data formats.



## 5. Cloud technologies

The additional lessons will introduce AWS, Microsoft Azure, Google Cloud, managed databases, object storage, file and block storage, containers, scalability, redundancy, cloud costs and data residency.

Practical work should begin with free local environments and simulated cloud resources so that students are not required to purchase cloud subscriptions.

### Proposed practical laboratories

| Lab | Practical activity |
|---|---|
| DF008-L01 | Design a cloud data architecture |
| DF008-L02 | Simulate uploading and retrieving objects |
| DF008-L03 | Compare storage solutions, reliability and costs |

### Additional teaching and visual examples

## DF008 — Cloud data infrastructure

### Visual 21 — Understanding scalable infrastructure



**scalability — static default state**



###### Low demand



![Low demand](diagrams/scalability-9.svg)


1 application server

###### Moderate demand



![Moderate demand](diagrams/scalability-10.svg)


2 application servers

###### High demand



![High demand](diagrams/scalability-11.svg)


4 application servers



### Visual 22 — Estimating infrastructure costs



**Cloud storage capacity and cost simulator — static default state**



Inputs: storage: 100; copies: 2; price: 0.5.

![Stored data copy](diagrams/cloud-cost-12.svg)

**100 GB**
Copy 1



![Stored data copy](diagrams/cloud-cost-13.svg)

**100 GB**
Copy 2

Required storage **200 GB**

Estimated monthly cost **R100.00**

Hypothetical educational pricing, not actual cloud provider tariffs. Additional services and transfer charges are excluded.



This teaches learners to calculate storage requirements, compare infrastructure alternatives and understand the cost implications of technical decisions.

#### Cloud reliability, costs and isolation

Cloud storage, compute and managed databases have different failure and billing characteristics. Availability describes access to a service, durability describes preservation of data, and backups enable recovery. Regions, permissions, encryption and lifecycle policies require explicit decisions.

Compare the cost and recovery requirements for storing a reproducible analytics export versus a transactional database. A replicated deletion may still remove all live replicas; backups need a tested restore process.
