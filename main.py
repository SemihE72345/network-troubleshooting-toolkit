def process_target(raw):
    target = raw.strip()
    return target


print("====================================")
print("   NETWORK TROUBLESHOOTING TOOLKIT")
print("====================================")
print("Welcome to the Network Troubleshooting Toolkit")
print("Version 0.1\n")

try:
    raw_target = input("Enter a hostname or IP address: ")
except KeyboardInterrupt:
    print("\nOperation cancelled by user.")
except EOFError:
    print("\nInput stream closed. No target received.")
else:
    network_target = process_target(raw_target)

    if network_target == "":
        print("Error: Network target cannot be empty.")
    else:
        print(f"Network target: {network_target}")
