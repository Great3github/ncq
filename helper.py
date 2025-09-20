import subprocess, argparse

class Helper():
    def checkDocker():
        try:
            
            result = subprocess.run(
                ['sudo', 'docker', 'info', '|', 'grep', '"Docker Root Dir"', '|', 'grep', '"/var/snap/docker/"'], 
                capture_output=True,
                text=True,  
                check=True  
            )

            # Access the captured output
            stdout_output = result.stdout
            stderr_output = result.stderr

            # You can now process stdout_output and stderr_output without them being printed
            print("Detected Docker installed by Snap. dockerSnapInstalled")
            # Example: print(f"Captured stdout:\n{stdout_output}")

        except subprocess.CalledProcessError as e:
            print("dockerNotFound Docker not found, proceeding...")

            #print(f"Command failed with error: {e}")
            #print(f"Captured stderr:\n{e.stderr}")
parser = argparse.ArgumentParser()
parser.add_argument("--checkDocker", help="Check if Docker is installed by Snap", action="store_true")
args = parser.parse_args()
if args.checkDocker: Helper.checkDocker()