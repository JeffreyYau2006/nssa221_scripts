#!/usr/bin/env python

# sudo chmod 755
# ./pingTest.py
# for rocky linuxx
import subprocess


def displayDefaultGateway():

	result = subprocess.run(["ip", "r"], capture_output = True, text = True)

	lines = result.stdout.split("\n") # new line
	#print(lines)
	for line in lines:
		fields = line.split()
		if len(fields) >= 3 and fields[0] == "default":
			return fields[2]
	
	return "Error: Bum ahh default gateway cannot be gotten fr fr it's all horsed to meet you"
			

def pingHost(host):
	subprocess.run(["ping", "-c", "4", host], stdout=subprocess.DEVNULL)
	print("ping good, connection good")

def main():
	running = True

	while running:
		print("1. Display the default gateway")
		print("2. Test Local Connectivity")
		print("3. Test Remote Connectivity")
		print("4. Test DNS Resolution")
		print("5. Exit bo")

		choice = input("Select an option (1-5): ").strip()
		gateway = displayDefaultGateway()
		
		if choice == "1":
			if gateway is not None:
				print("\n yo ur default gateway here: ", gateway)
			else:
				print("\n default gateway not found brah")

		elif choice == "2":
			if gateway is not None:
				pingHost(gateway)
				print("yay local connection is good")
			else:
				print("\n sum happend no gateway and no local connection or sum :dizzy:")

		elif choice == "3":
			pingHost("129.21.3.17")

		elif choice == "4":
			pingHost("www.google.com")

		elif choice == "5":
			print("\nExiting script. Goodbye!")
			running = False
		else:
			print("\n pls stop trolling and choose a number")


main()




