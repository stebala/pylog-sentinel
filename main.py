import sys
program_name = 'Pylog Sentinel'
version = '0.1'
log_file = 'logs/sample.log'
failed_attempts = 0
successful_attempts = 0

print(f'---{program_name}---')
print(f'---Version: {version}---')
print(f'Log file: {log_file}')

events = []
failed_ips = []

try:
    with open(log_file, 'r') as file:
        for line in file:
            parts = line.split()
            if len(parts) < 5:
                print(f'[WARNING] Invalid log line skipped')
                continue
            status = parts[2]
            valid_statuses = {'SUCCESS', 'FAILED'}
            if status not in valid_statuses:
                print(f'[WARNING] Invalid status skipped')
                continue
            ip_address = parts[4]
            ip_address = ip_address.replace('ip=', '')
            if ip_address == '' or '.' not in ip_address:
                print(f'[WARNING] Invalid IP address skipped')
                continue
            if status == 'FAILED':
                failed_ips.append(ip_address)
            events.append(status)
except FileNotFoundError:
    print(f'[ERROR] Log file not found: {log_file}')
    sys.exit(1)

ip_counts = {}

for ip in failed_ips:
    if ip in ip_counts:
        ip_counts[ip] += 1
    else:
        ip_counts[ip] = 1

total_events = len(events)
print(f'Total events: {total_events}')

for event in events:
    if event == 'SUCCESS':
        successful_attempts += 1
    elif event == 'FAILED':
        failed_attempts += 1

print(f'Successful attempts: {successful_attempts}')
print(f'Failed attempts: {failed_attempts}')

def calculate_failure_rate(failed_attempts, total_events):
    if total_events == 0:
        return 0
    else:
        result = (failed_attempts / total_events) * 100
        return result

failure_rate = calculate_failure_rate(failed_attempts, total_events)

if failed_attempts <= 4:
    print(f'[NORMAL] Failure rate: {failure_rate}%')
elif failed_attempts <= 9:
    print(f'[WARNING] Failure rate: {failure_rate}%')
else:
    print(f'[CRITICAL] Failure rate: {failure_rate}%')

print('--- IP Threat Detection ---')

for ip, count in ip_counts.items():
    if count <= 4:
        print(f'[NORMAL] {ip} - {count} failed attempts')
    elif count <= 9:
        print(f'[WARNING] {ip} - {count} failed attempts')
    else:
        print(f'[CRITICAL] {ip} - {count} failed attempts')