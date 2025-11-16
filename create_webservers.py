import boto3
target=boto3.client('ec2')
response = target.describe_subnets()
user_data = """#!/bin/bash
yum install httpd -y
systemctl restart httpd
cd /var/www/html
echo "<html><body><h1> hello from $(hostname -f), this is Zain Malik! </h1></body></html>" > index.html
systemctl enable httpd
"""
def create_instance (subnet_id):
        instance = target.run_instances(
        ImageId = 'ami-0c614dee691cbbf37',
        MinCount = 1,
        MaxCount = 1,
        InstanceType = "t2.micro",
        KeyName = "demo-key",
        SubnetId = subnet_id,
        UserData = user_data )

        for instances in instance["Instances"]:
                instance_id = instances["InstanceId"]
                private_IP = instances["PrivateIpAddress"]
                print("Created Instance with ID:", instance_id, "Subnet ID:", subnet_id, "Private IP:", private_IP)

if response['Subnets']:
    for subnet in response['Subnets']:
        subnet_id = subnet['SubnetId']
        create_instance(subnet_id)
else:
    print("Subnet not found.")