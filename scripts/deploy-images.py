import os
import paramiko
import sys

ec2_ip = sys.argv[1]
image_dir = "./images"

ssh = paramiko.SSHClient()
ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
ssh.connect(ec2_ip, username="ec2-user", key_filename="~/.ssh/id_rsa")

sftp = ssh.open_sftp()
for file in os.listdir(image_dir):
    sftp.put(os.path.join(image_dir, file), f"/var/www/html/{file}")

sftp.close()
ssh.close()
print(f"Images deployed to EC2 at {ec2_ip}")