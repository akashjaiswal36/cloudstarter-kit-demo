#!/bin/bash
# Deploy static images to EC2 web directory

EC2_IP=$1
IMAGE_DIR="./images"

scp -r $IMAGE_DIR ec2-user@$EC2_IP:/var/www/html/
echo "Images deployed to EC2 at $EC2_IP"