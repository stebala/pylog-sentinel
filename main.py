import sys
import json
import os
from datetime import datetime

# Config and counters
program_name = 'Pylog Sentinel'
version = '0.1'
failed_attempts = 0
successful_attempts = 0

if len(sys.argv) < 2:
    print('[ERROR] Usage: python3 main.py <log_file>')
    sys.exit(1)

log_file = sys.argv[1]

print(f'---{program_name}---')
print(f'---Version: {version}---')
print(f'Log file: {log_file}')

# Storage lists
events = []
failed_ips = []

# Count failed login attempts per IP
def count_failed_ips(failed_ips):
    counts = {}
    for ip in failed_ips:
        if ip in counts:
            counts[ip] += 1
        else:
            counts[ip] = 1
    return counts

# Determine severity level from attempt count
def get_severity(count):
    if count <= 4:
        return 'NORMAL'
    elif count <= 9:
        return 'WARNING'
    else:
        return 'CRITICAL'

# Validate login status value
def is_valid_status(status):
    if status == 'SUCCESS' or status == 'FAILED':
        return True
    else:
        return False

# Validate IPv4 address format (4 octets, 0-255)
def is_valid_ip(ip_address):
    octets = ip_address.split('.')
    if len(octets) != 4:
        return False

    for octet in octets:
        if not octet.isdigit():
            return False
        number = int(octet)
        if number < 0 or number > 255:
            return False

    return True

# Read and parse log file
try:
    with open(log_file, 'r') as file:
        for line in file:
            parts = line.split()
            if len(parts) < 5:
                print(f'[WARNING] Invalid log line skipped')
                continue
            status = parts[2]
            result = is_valid_status(status)
            if result == False:
                print(f'[WARNING] Invalid Status skipped')
                continue
            ip_address = parts[4].replace('ip=', '')
            if is_valid_ip(ip_address) == False:
                print(f'[WARNING] Invalid IP address skipped')
                continue
            if status == 'FAILED':
                failed_ips.append(ip_address)
            events.append(status)

except FileNotFoundError:
    print(f'[ERROR] Log file not found: {log_file}')
    sys.exit(1)

# Count failed attempts per IP
ip_counts = count_failed_ips(failed_ips)

# Calculate total, success, and failed events
total_events = len(events)
print(f'Total events: {total_events}')

for event in events:
    if event == 'SUCCESS':
        successful_attempts += 1
    elif event == 'FAILED':
        failed_attempts += 1

print(f'Successful attempts: {successful_attempts}')
print(f'Failed attempts: {failed_attempts}')

# Calculate failure rate percentage
def calculate_failure_rate(failed_attempts, total_events):
    if total_events == 0:
        return 0
    else:
        result = (failed_attempts / total_events) * 100
        return result

failure_rate = calculate_failure_rate(failed_attempts, total_events)
print(f'[{get_severity(failed_attempts)}] Failure rate: {failure_rate}%')

# Print IP threat detection summary
print('--- IP Threat Detection ---')

for ip, count in ip_counts.items():
    print(f'[{get_severity(count)}] {ip} - {count} failed attempts')

# Build report dictionary
report = {
    'program': program_name,
    'version': version,
    'log_file': log_file,
    'total_events': total_events,
    'successful_attempts': successful_attempts,
    'failed_attempts': failed_attempts,
    'failure_rate': failure_rate,
    'severity': get_severity(failed_attempts),
    'failed_ips': ip_counts
}

import sys
import json
import os
from datetime import datetime

# Config and counters
program_name = 'Pylog Sentinel'
version = '0.1'
failed_attempts = 0
successful_attempts = 0

if len(sys.argv) < 2:
    print('[ERROR] Usage: python3 main.py <log_file>')
    sys.exit(1)

log_file = sys.argv[1]

print(f'---{program_name}---')
print(f'---Version: {version}---')
print(f'Log file: {log_file}')

# Storage lists
events = []
failed_ips = []

# Count failed login attempts per IP
def count_failed_ips(failed_ips):
    counts = {}
    for ip in failed_ips:
        if ip in counts:
            counts[ip] += 1
        else:
            counts[ip] = 1
    return counts

# Determine severity level from attempt count
def get_severity(count):
    if count <= 4:
        return 'NORMAL'
    elif count <= 9:
        return 'WARNING'
    else:
        return 'CRITICAL'

# Validate login status value
def is_valid_status(status):
    if status == 'SUCCESS' or status == 'FAILED':
        return True
    else:
        return False

# Validate IPv4 address format (4 octets, 0-255)
def is_valid_ip(ip_address):
    octets = ip_address.split('.')
    if len(octets) != 4:
        return False

    for octet in octets:
        if not octet.isdigit():
            return False
        number = int(octet)
        if number < 0 or number > 255:
            return False

    return True

# Read and parse log file
try:
    with open(log_file, 'r') as file:
        for line in file:
            parts = line.split()
            if len(parts) < 5:
                print(f'[WARNING] Invalid log line skipped')
                continue
            status = parts[2]
            result = is_valid_status(status)
            if result == False:
                print(f'[WARNING] Invalid Status skipped')
                continue
            ip_address = parts[4].replace('ip=', '')
            if is_valid_ip(ip_address) == False:
                print(f'[WARNING] Invalid IP address skipped')
                continue
            if status == 'FAILED':
                failed_ips.append(ip_address)
            events.append(status)

except FileNotFoundError:
    print(f'[ERROR] Log file not found: {log_file}')
    sys.exit(1)

# Count failed attempts per IP
ip_counts = count_failed_ips(failed_ips)

# Calculate total, success, and failed events
total_events = len(events)
print(f'Total events: {total_events}')

for event in events:
    if event == 'SUCCESS':
        successful_attempts += 1
    elif event == 'FAILED':
        failed_attempts += 1

print(f'Successful attempts: {successful_attempts}')
print(f'Failed attempts: {failed_attempts}')

# Calculate failure rate percentage
def calculate_failure_rate(failed_attempts, total_events):
    if total_events == 0:
        return 0
    else:
        result = (failed_attempts / total_events) * 100
        return result

failure_rate = calculate_failure_rate(failed_attempts, total_events)
print(f'[{get_severity(failed_attempts)}] Failure rate: {failure_rate}%')

# Print IP threat detection summary
print('--- IP Threat Detection ---')

for ip, count in ip_counts.items():
    print(f'[{get_severity(count)}] {ip} - {count} failed attempts')

# Build report dictionary
report = {
    'program': program_name,
    'version': version,
    'log_file': log_file,
    'total_events': total_events,
    'successful_attempts': successful_attempts,
    'failed_attempts': failed_attempts,
    'failure_rate': failure_rate,
    'severity': get_severity(failed_attempts),
    'failed_ips': ip_counts
}

# Save timestamped JSON report in reports/
os.makedirs('reports', exist_ok=True)
timestamp = datetime.now().strftime