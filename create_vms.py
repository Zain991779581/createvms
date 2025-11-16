import boto3
target= boto3.client('ec2')

userdataVM2 = """#!/bin/bash
yum update -y
yum install docker -y
systemctl start docker
docker run -p 8081:80 -d nginx
docker run -p 8082:80 -d nginx
docker run --name mongodb1 -d -p 27017:27017 mongo"""

userdataVM3 = """#!/bin/bash
yum update -y
yum install docker -y
systemctl start docker
docker run -p 8083:80 -d nginx
docker run -p 8084:80 -d nginx
docker run --name mongodb1 -d -p 27017:27017 mongo
"""

subnetMap = {subnet['CidrBlock']: subnet['SubnetId'] for subnet in target.describe_subnets()['Subnets']}
subnetInfo = { "172.31.0.0/20": "",   "172.31.16.0/20": userdataVM2, "172.31.32.0/20": userdataVM3 } #first value is left blank as there is no user data inputted
def create_instance(subnet_id, user_data):
    instance = target.run_instances(
    ImageId='ami-05b10e08d247fb927',
    MinCount=1,
    MaxCount=1,
    InstanceType="t2.micro",
    KeyName="demo-key",
    SubnetId=subnet_id,
    UserData=user_data )
    for instances in instance["Instances"]:
        instance_id = instances["InstanceId"]
        private_ip = instances["PrivateIpAddress"]
        print(f"Created Instance with ID: {instance_id}, CIDR: {cidr},  Subnet ID: {subnet_id}, Private IP: {private_ip}")
        
for cidr, user_data in subnetInfo.items():
    subnet_id = subnetMap.get(cidr)
    if subnet_id:
        create_instance(subnet_id, user_data)
    else:
        print(f"Subnet with CIDR {cidr} not found.")
                                                                 