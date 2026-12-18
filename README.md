# aws-ebs-volume-cleanup-automation
A Python-based AWS automation tool using Boto3 to identify and safely delete encrypted, unattached EBS volumes based on resource tags, helping streamline cloud resource management and eliminate unnecessary storage resources.
# AWS EBS Volume Cleanup Automation Using Python & Boto3

## 📌 Project Overview

This project demonstrates how to automate the identification and cleanup of **Amazon Elastic Block Store (EBS) volumes** using **Python and AWS Boto3**.

Managing unused cloud resources is an important aspect of **AWS infrastructure management and cost optimization**.

This Python automation script identifies EBS volumes based on specific **AWS resource tags**, verifies their **encryption status**, and selectively deletes eligible volumes.

The project demonstrates practical skills in **AWS Cloud Automation, Python Scripting, Boto3, and Infrastructure Management**.

---

## 🎯 Project Objectives

The primary objectives of this project are:

- ✅ **Automate AWS EBS Volume Discovery**
- ✅ **Identify EBS Volumes Using Resource Tags**
- ✅ **Filter Volumes Based on Encryption Status**
- ✅ **Automate Cleanup of Eligible EBS Volumes**
- ✅ **Reduce Manual Infrastructure Management**
- ✅ **Support Cloud Resource Optimization**

---

## 🛠️ Technologies Used

| Technology | Purpose |
|------------|---------|
| **Python 3** | Automation scripting |
| **AWS EC2** | Cloud infrastructure management |
| **Amazon EBS** | Block storage management |
| **Boto3** | AWS SDK for Python |
| **AWS IAM** | Authentication and authorization |
| **GitHub** | Version control and documentation |

---

## ⚙️ How the Automation Works

### **Step 1: Establish AWS Connection**

The script establishes a connection to **Amazon EC2** using the **Boto3 Python SDK**.

AWS credentials are retrieved from the configured AWS environment or IAM credentials.

### **Step 2: Retrieve EBS Volumes**

The script uses the **describe_volumes()** method to retrieve EBS volume information from the configured AWS region.

### **Step 3: Filter Volumes Using AWS Tags**

The script identifies EBS volumes matching the following resource tags:

- **Project:** zomato
- **Environment:** dev

Using resource tags helps target specific infrastructure resources.

### **Step 4: Check Encryption Status**

The script examines the **Encrypted** property of each EBS volume.

Only volumes with encryption enabled are selected for cleanup.

### **Step 6: Delete Eligible EBS Volumes**

After identifying eligible volumes, the script uses the **delete_volume()** method to perform the cleanup operation.

---

## 📋 Prerequisites

Before running the automation script, ensure the following requirements are met:

- **Python 3** installed
- **AWS Account** with appropriate permissions
- **AWS CLI** installed and configured
- **Boto3 Python Library** installed
- **IAM Permissions** to describe and delete EBS volumes

---

## 🚀 Installation and Execution

### **Step 1: Install Required Dependencies**

```bash
pip install boto3
```

### **Step 3: Configure AWS Credentials**

```bash
aws configure
```

Configure the following details:

- **AWS Access Key ID**
- **AWS Secret Access Key**
- **Default AWS Region**
- **Output Format**


### **Step 5: Execute EBS Cleanup**

```bash
python3 ebs_cleanup.py --delete
```

## 🔐 Security Best Practices

The following security practices are incorporated into the automation design:

- **No Hardcoded AWS Credentials:** Uses the standard AWS credential provider chain.
- **Tag-Based Resource Filtering:** Targets only resources matching predefined tags.
- **Encryption Verification:** Identifies volumes based on encryption status.
- **Volume State Validation:** Excludes attached EBS volumes.
- **Dry-Run Functionality:** Allows administrators to review eligible volumes before deletion.
- **Exception Handling:** Captures AWS API errors during execution.
- **Logging:** Provides visibility into resource identification and deletion attempts.

---

## 📈 Benefits of AWS EBS Automation

### **1. Reduced Manual Effort**

Automates repetitive AWS resource discovery and cleanup tasks.

### **2. Improved Resource Management**

Uses AWS resource tags to identify storage volumes belonging to specific projects and environments.

### **3. Cost Optimization**

Helps identify unnecessary EBS storage resources that may contribute to additional AWS costs.

### **4. Operational Consistency**

Applies predefined filtering conditions across matching EBS volumes.

---

## 🎯 Conclusion

This project demonstrates the practical implementation of **AWS infrastructure automation using Python and Boto3**.

By combining **resource tagging, encryption checks, volume state validation, and conditional deletion**, the automation provides a structured approach to managing unused AWS EBS volumes.

The project highlights fundamental **DevOps principles**, including:

- **Infrastructure Automation**
- **Cloud Resource Management**
- **Operational Efficiency**
- **Security Best Practices**
- **Cloud Cost Awareness**

---

---

⭐ **If you find this project useful, consider giving the repository a star!**
