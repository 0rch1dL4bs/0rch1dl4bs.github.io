+++
title = "AWS Practicum Module"
date = 2026-11-10
weight = 10
description = "AWS Practicum Guide."
draft = false
+++

## Cloud Computing Preparation
**Method:** Theory (30%) & Hands-On Lab (70%)  
**Target Output:** Building a Distributed Multi-AZ Web Architecture (TechNova Standard Case)

---

## SESSION 1: CLOUD FOUNDATION & IDENTITY MANAGEMENT (IAM)
**Duration:** 2 Hours  
**Ratio:** 25 Min Theory | 65 Min Practice

### 1. Theoretical Foundation (30%)
* **AWS Shared Responsibility Model:** AWS is responsible for security *of* the Cloud (physical infrastructure), while customers are responsible for security *in* the Cloud (OS, firewall, credentials, data).
* **Least Privilege Principle:** Users are granted only the minimum permissions necessary to perform their tasks.
* **IAM Components:**
  * **Root Account:** Initial super-admin credentials; **must not** be used for daily operations.
  * **IAM Users & Groups:** Identity entities for personnel and collective permission management.
  * **IAM Policies:** Declarative JSON documents defining permissions (*Effect: Allow/Deny, Action, Resource*).

---

### 2. Hands-on Lab 1: IAM Hardening & Delegation (70%)

#### Scenario
TechNova requires the root account to be secured with MFA. You must set up an operational delegation account named `web-admin` that belongs to the `WebAdminGroup` with full administrative permissions.

#### Procedure

##### A. Secure Root Account
1. Log in to AWS Management Console using the Root email account.
2. In the top search bar, type **IAM**, then select **Dashboard**.
3. In the **Security recommendations** section, click **Add MFA**.
4. Name the MFA device: `Root-Authenticator`.
5. Open Google Authenticator/Authy app on your smartphone, scan the QR code on screen.
6. Enter 2 consecutive TOTP codes, then click **Add MFA**.

##### B. Create User Group & New User
1. In the left IAM panel, click **User groups** → click **Create group**.
2. Enter **User group name**: `WebAdminGroup`.
3. In the **Attach permissions policies** table, search for and check: `AdministratorAccess`.
4. Click **Create user group**.
5. In the left panel, click **Users** → click **Create user**.
6. Configure user identity:
   * **User name**: `web-admin`
   * Check: **Provide user access to the AWS Management Console**.
   * Select: **I want to create an IAM user**.
   * Console password: Choose **Custom password** (create a strong password).
   * Uncheck: *Users must change their password at next sign-in* (for lab efficiency).
7. Click **Next**. On the **Set permissions** page, select **Add user to group**.
8. Check group `WebAdminGroup`, click **Next**, then click **Create user**.
9. Copy the dedicated Console Login URL for your account (format: `https://<account-id>.signin.aws.amazon.com/console`).

##### C. Verify Access
1. Open an **Incognito / Private Browsing** window.
2. Open the copied console login URL.
3. Log in as user `web-admin`. Verify the AWS dashboard opens normally without using root credentials.

---

## SESSION 2: NETWORKING ARCHITECTURE (VPC) & COMPUTE (EC2)
**Duration:** 3 Hours  
**Ratio:** 35 Min Theory | 100 Min Practice

### 1. Theoretical Foundation (30%)
* **Amazon Virtual Private Cloud (VPC):** Logically isolated virtual network on AWS.
* **CIDR Notation:** IP addressing based on blocks. Prefix `/16` equals 65,536 private IP addresses, while `/24` equals 256 IP addresses (AWS reserves the first 5 and last IP addresses per subnet).
* **Public vs Private Subnet:**
  * **Public Subnet:** Route table directs default route `0.0.0.0/0` to **Internet Gateway (IGW)**.
  * **Private Subnet:** No direct route to IGW; outbound internet access only through NAT Gateway.
* **Security Group vs Network ACL:** Security Group is *stateful* (inbound rules automatically allow related outbound responses) and operates at instance/ENI level.

---

### 2. Hands-on Lab 2: Multi-AZ VPC Topology & Web Server Cluster (70%)

```
Topology to Build:
VPC: 10.30.0.0/16 (Region: us-east-1)
 ├── Internet Gateway (IGW)
 ├── Public Route Table (0.0.0.0/0 -> IGW)
 ├── AZ us-east-1a:
 │    └── Public Subnet 1: 10.30.10.0/24 --> [EC2: Cloud Web 1]
 ├── AZ us-east-1b:
 │    └── Public Subnet 2: 10.30.20.0/24 --> [EC2: Cloud Web 2]
 └── AZ us-east-1a:
      └── Private Subnet 1: 10.30.50.0/24 (For RDS Database)
```

#### Procedure

##### A. Create Virtual Private Cloud (VPC)
1. Select Region: **US East (N. Virginia) `us-east-1`**.
2. Go to **VPC** dashboard → click **Create VPC**.
3. Select **VPC only** option.
4. Fill parameters:
   * **Name tag**: `VPC-Cloud`
   * **IPv4 CIDR block**: `10.30.0.0/16`
5. Click **Create VPC**.
6. Click the created VPC → **Actions** → **Edit VPC settings** → check **Enable DNS hostnames** → click **Save changes**.

##### B. Create Subnets
In **Subnets** menu → click **Create subnet** (select VPC: `VPC-Cloud`):
1. **Public Subnet 1**:
   * Name: `Cloud-Public-1`
   * Availability Zone: `us-east-1a`
   * IPv4 CIDR block: `10.30.10.0/24`
2. Click **Add new subnet** → **Public Subnet 2**:
   * Name: `Cloud-Public-2`
   * Availability Zone: `us-east-1b`
   * IPv4 CIDR block: `10.30.20.0/24`
3. Click **Add new subnet** → **Private Subnet 1**:
   * Name: `Cloud-Private-1`
   * Availability Zone: `us-east-1a`
   * IPv4 CIDR block: `10.30.50.0/24`
4. Click **Create subnet**.
5. Select `Cloud-Public-1` → **Actions** → **Edit subnet settings** → check **Enable auto-assign public IPv4 address** → Save. Repeat for `Cloud-Public-2`.

##### C. Configure Internet Gateway & Routing
1. **Internet gateways** menu → click **Create internet gateway**.
   * Name tag: `VPC-Cloud-IGW` → click **Create**.
2. Select the IGW → **Actions** → **Attach to VPC** → select `VPC-Cloud` → click **Attach**.
3. **Route tables** menu → click **Create route table**:
   * Name: `RT-Public` | VPC: `VPC-Cloud` → **Create**.
4. Select `RT-Public` → **Routes** tab → click **Edit routes**:
   * Click **Add route**: Destination `0.0.0.0/0` → Target **Internet Gateway** (`VPC-Cloud-IGW`).
   * Click **Save changes**.
5. **Subnet associations** tab → click **Edit subnet associations**:
   * Check `Cloud-Public-1` and `Cloud-Public-2` → click **Save associations**.

##### D. Configure Security Group
1. **Security groups** menu → click **Create security group**.
2. Fill form:
   * **Security group name**: `Web-SG`
   * **Description**: `Allow HTTP and SSH access`
   * **VPC**: Select `VPC-Cloud`
3. Configure **Inbound rules**:
   * **Rule 1**: Type `SSH` (Port 22), Source `Anywhere-IPv4` (`0.0.0.0/0`).
   * **Rule 2**: Type `HTTP` (Port 80), Source `Anywhere-IPv4` (`0.0.0.0/0`).
4. Click **Create security group**.

##### E. Provision EC2 Instance Cluster
1. Open **EC2** service → click **Launch instances**.
2. Configure **Cloud Web 1**:
   * **Name**: `Cloud Web 1`
   * **AMI**: Amazon Linux 2 AMI (HVM) Kernel 5.10 / Amazon Linux 2023
   * **Instance type**: `t2.micro` (or `t3.micro`)
   * **Key pair**: Create new key pair `lks-key` (.pem) and download to computer.
   * **Network settings** (click *Edit*):
     * VPC: `VPC-Cloud`
     * Subnet: `Cloud-Public-1`
     * Auto-assign public IP: `Enable`
     * Firewall: *Select existing security group* → select `Web-SG`.
   * **Advanced details** → **User data** column:
     ```bash
     #!/bin/bash
     yum update -y
     yum install -y httpd php
     systemctl start httpd
     systemctl enable httpd
     echo "<h1>TechNova Web Cluster - Server: Cloud Web 1</h1>" > /var/www/html/index.php
     ```
3. Click **Launch instance**.
4. Repeat for **Cloud Web 2**:
   * **Name**: `Cloud Web 2`
   * Subnet: `Cloud-Public-2`
   * Security Group: `Web-SG`
   * **User data**:
     ```bash
     #!/bin/bash
     yum update -y
     yum install -y httpd php
     systemctl start httpd
     systemctl enable httpd
     echo "<h1>TechNova Web Cluster - Server: Cloud Web 2</h1>" > /var/www/html/index.php
     ```
5. Click **Launch instance**.

##### F. Verify Web Access
1. Copy **Public IPv4 address** from `Cloud Web 1`, open in new browser tab. Verify display: `TechNova Web Cluster - Server: Cloud Web 1`.
2. Open **Public IPv4 address** from `Cloud Web 2`. Verify server 2 content.

---

## SESSION 3: HIGH AVAILABILITY (ALB), STORAGE (S3), & DATABASE (RDS)
**Duration:** 3 Hours  
**Ratio:** 35 Min Theory | 100 Min Practice

### 1. Theoretical Foundation (30%)
* **Application Load Balancer (ALB):** Operates at Layer 7 (HTTP/HTTPS) of the OSI model. Receives incoming traffic and intelligently distributes it to backend instances based on target group and *health checks*.
* **Amazon Simple Storage Service (S3):** Highly durable (*11 nines durability*) distributed object storage, key-value based, ideal for static web files.
* **Amazon Relational Database Service (RDS):** Managed relational database service (auto-patching, backup, multi-AZ failover). Placed in private subnet to prevent direct internet exploitation.

---

### 2. Hands-on Lab 3: Load Balancer, S3 Bucket, & DB Subnet Group (70%)

#### Procedure

##### A. Create Target Group & Application Load Balancer
1. In EC2 panel, select **Target groups** → click **Create target group**.
   * Target type: **Instances**
   * Target group name: `TG-Web-Cluster`
   * Protocol / Port: `HTTP` / `80`
   * VPC: `VPC-Cloud`
   * Health check path: `/index.php`
2. Click **Next**.
3. In **Available instances**, check `Cloud Web 1` and `Cloud Web 2`.
4. Click **Include as pending below** → click **Create target group**.
5. In left panel, click **Load balancers** → click **Create load balancer**.
6. Select **Application Load Balancer** → click **Create**:
   * **Load balancer name**: `ALB-TechNova`
   * **Scheme**: `Internet-facing`
   * **IP address type**: `IPv4`
   * **Network mapping**:
     * VPC: `VPC-Cloud`
     * Mappings: Check AZ `us-east-1a` (select `Cloud-Public-1`) and AZ `us-east-1b` (select `Cloud-Public-2`).
   * **Security groups**: Select `Web-SG`.
   * **Listeners and routing**: Protocol HTTP (Port 80) → Default action: forward to `TG-Web-Cluster`.
7. Click **Create load balancer**. Wait until status changes from *Provisioning* to **Active** (2–3 minutes).
8. Copy **DNS name** from load balancer (example: `ALB-TechNova-12345.us-east-1.elb.amazonaws.com`).
9. Access the DNS URL in browser and refresh repeatedly. The web page will alternate showing responses from *Cloud Web 1* and *Cloud Web 2*.

##### B. Create S3 Storage (Static Assets)
1. Open **Amazon S3** → click **Create bucket**.
2. Enter parameters:
   * **Bucket name**: `lks-technova-<participant-number>-storage` (globally unique, lowercase and hyphens only).
   * **AWS Region**: `US East (N. Virginia) us-east-1`.
   * Uncheck **Block all public access** (confirm checkbox warning below).
3. Click **Create bucket**.
4. Go to bucket details → **Permissions** tab → select **Bucket policy** → click **Edit**. Enter the following public read policy:
   ```json
   {
       "Version": "2012-10-17",
       "Statement": [
           {
               "Sid": "PublicReadGetObject",
               "Effect": "Allow",
               "Principal": "*",
               "Action": "s3:GetObject",
               "Resource": "arn:aws:s3:::lks-technova-<participant-number>-storage/*"
           }
       ]
   }
   ```
   *(Replace `<participant-number>` with your bucket name)* → click **Save changes**.

##### C. Configure Amazon RDS (Private Database)
1. Create Additional Subnet for minimum Multi-AZ DB Subnet Group requirement:
   * Go to VPC Subnets → **Create Subnet**:
     * Name: `Cloud-Private-2`
     * VPC: `VPC-Cloud`
     * AZ: `us-east-1b`
     * CIDR: `10.30.60.0/24` → click **Create**.
2. Create Database-specific Security Group:
   * Create SG named `DB-SG` on `VPC-Cloud`.
   * **Inbound rules**: Port `3306` (MySQL/Aurora), Source set to Security Group `Web-SG` (only web servers can communicate with database).
3. Open **RDS** → **Subnet groups** menu → click **Create DB subnet group**:
   * Name: `rds-private-group`
   * VPC: `VPC-Cloud`
   * Add subnets: Select AZ `us-east-1a` and `us-east-1b`, then select CIDR `10.30.50.0/24` and `10.30.60.0/24`.
   * Click **Create**.
4. Go to **Databases** menu → click **Create database**:
   * Engine: **MySQL**
   * Templates: **Free tier**
   * DB instance identifier: `technova-db`
   * Master username: `admin` | Password: `Password123!`
   * Connectivity:
     * VPC: `VPC-Cloud`
     * DB Subnet Group: `rds-private-group`
     * Public access: **No**
     * VPC Security Group: Select `DB-SG`
5. Click **Create database** (database status will become *Creating*).

---

## SESSION 4: CLOUD AUTOMATION & AWS CLI
**Duration:** 2 Hours  
**Ratio:** 20 Min Theory | 70 Min Practice

### 1. Theoretical Foundation (30%)
* **Command Line Interface (CLI):** Unified interface to manage all AWS resources programmatically via terminal, essential for automation and DevOps pipeline integration (CI/CD).
* **Infrastructure as Code (IaC):** Approach to managing infrastructure through versioned definition/code files (like AWS CloudFormation or HashiCorp Terraform), not manual console clicks.

---

### 2. Hands-on Lab 4: File Transfer & Audit Automation via AWS CLI (70%)

#### Procedure

##### A. Configure CLI from EC2 Instance
1. Connect your terminal to instance `Cloud Web 1` via SSH:
   ```bash
   chmod 400 lks-key.pem
   ssh -i lks-key.pem ec2-user@<CLOUD_WEB_1_PUBLIC_IP>
   ```
2. Create IAM Access Key for user `web-admin`:
   * Open AWS Console → IAM → Users → `web-admin` → Security credentials.
   * Click **Create access key** → select **Command Line Interface (CLI)** → save the `.csv` file containing *Access Key ID* and *Secret Access Key*.
3. On the SSH terminal of the EC2 instance, initialize credentials:
   ```bash
   aws configure
   ```
   * *AWS Access Key ID*: Enter your Access Key
   * *AWS Secret Access Key*: Enter your Secret Key
   * *Default region name*: `us-east-1`
   * *Default output format*: `json`

##### B. Object Storage Manipulation via CLI
1. Create local dummy web asset file on server:
   ```bash
   echo "Welcome to LKS Cloud Computing Portal" > /home/ec2-user/logo-test.txt
   ```
2. Copy the file to S3 Bucket using AWS CLI:
   ```bash
   aws s3 cp /home/ec2-user/logo-test.txt s3://lks-technova-<participant-number>-storage/
   ```
3. Verify bucket contents via CLI:
   ```bash
   aws s3 ls s3://lks-technova-<participant-number>-storage/
   ```
4. Test access via browser:
   Open `https://lks-technova-<participant-number>-storage.s3.amazonaws.com/logo-test.txt`. The text file should be readable directly.

##### C. Programmatic Infrastructure Status Query
Run JSON query to check running EC2 instance status:
```bash
aws ec2 describe-instances \
    --filters "Name=instance-state-name,Values=running" \
    --query "Reservations[*].Instances[*].[InstanceId,PrivateIpAddress,PublicIpAddress,State.Name]" \
    --output table
```

---

## SESSION 5: LKS STANDARD EXAM SIMULATION (TECHNOVA CASE) & EVALUATION
**Duration:** 2 Hours  
**Ratio:** 10 Min Briefing | 75 Min Independent Practical Exam

### 1. Student Competency Test Worksheet

#### Work Instructions
Complete the simulation scenario below independently without consulting the guide modules. You act as a Cloud Engineer responsible for building TechNova application infrastructure from scratch within 75 minutes.

```
Student Task Checklist:
[ ] 1. IAM: Create user "web-admin" in group "WebAdminGroup" (Policy: AdministratorAccess).
[ ] 2. VPC: Create VPC "VPC-Cloud" (10.30.0.0/16).
[ ] 3. Subnets:
      - Cloud-Public-1 (10.30.10.0/24) in us-east-1a
      - Cloud-Public-2 (10.30.20.0/24) in us-east-1b
      - Cloud-Private-1 (10.30.50.0/24) in us-east-1a
[ ] 4. Gateway & Routing: Attach IGW to VPC, associate default route to both public subnets.
[ ] 5. Compute: Deploy two Amazon Linux EC2 ("Cloud Web 1" & "Cloud Web 2") in respective AZs.
[ ] 6. Application Server: Install web server Apache/Nginx + PHP via automated User Data script.
[ ] 7. Load Balancer: Deploy ALB "ALB-TechNova" routing port 80 traffic to both instances.
[ ] 8. Verification: ALB DNS URL successfully load balances content from both web servers.
```

---

### 2. Evidence Submission Format (Screenshot Documentation)
Students must submit a PDF report containing verification screenshots:
1. **Screen 1:** IAM User & User Group page with attached policies.
2. **Screen 2:** VPC Resource Map showing VPC, 3 Subnets, and Route Table connected to IGW.
3. **Screen 3:** EC2 instance status `Cloud Web 1` and `Cloud Web 2` showing *Running* with *2/2 checks passed*.
4. **Screen 4:** Browser display accessing Application Load Balancer DNS showing alternating content from both servers.

---

### 3. Industrial Standard Assessment Rubric (Measurement & Judgement)

| Sub-Criteria | Measurement Parameter | Weight | Score Achieved |
| :--- | :--- | :--- | :--- |
| **Security (IAM)** | User `web-admin` in correct group; MFA configured. | 15% | |
| **Networking (VPC)** | VPC CIDR block and multi-AZ subnetting per topology spec. | 25% | |
| **Compute & Web** | Web server installed automatically via script; serves port 80 independently. | 25% | |
| **High Availability** | Target group *healthy* status; ALB distributes traffic to 2 AZs. | 25% | |
| **Evidence Management** | Complete, neat screenshots per CIS standard format. | 10% | |
| **TOTAL** | | **100%** | |