echo 'The following command will be run to check if Docker is installed by Snap: sudo docker info | grep "Docker Root Dir" | grep "/var/snap/docker/"'
if [[ $(python3 ./helper.py --checkDocker) == *"dockerSnapInstalled"* ]];
then
echo "Removing docker now..."
sudo snap remove docker
fi
