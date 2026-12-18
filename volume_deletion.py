import boto3, pprint

aws_region = "ap-south-1"
aws_access_key = "****************"
aws_secret_key = "****************"

client = boto3.client('ec2',aws_access_key_id = aws_access_key, aws_secret_access_key = aws_secret_key, region_name = aws_region)

response = client.describe_volumes(
         Filters=[
        {
            'Name': 'tag:Project',
            'Values': [
                'zomato'
            ]
        },

        {
            'Name': 'tag:Environment',
            'Values': [
                'dev'
            ]
        }])

for volume in response['Volumes']:

  vol_id = volume['VolumeId']
  vol_enc = volume['Encrypted']

  if vol_enc == True:
    print(f"Deleting volume with id {vol_id:<25}")
    client.delete_volume(VolumeId = vol_id)
