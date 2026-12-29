print("====================================")
print("   NETWORK TROUBLESHOOTING TOOLKIT")
print("====================================")
print("Welcome to the Network Troubleshooting Toolkit")
print("Version 0.1")
print("")

temp_target = input("Enter a hostname or IP address: ")
network_target = temp_target.strip()
if (network_target == ""):
    print("Error: Network target cannot be empty.")
else:
    print(f"Network target: {network_target}")