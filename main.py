program_name = 'Pylog Sentinel'
version = '0.1'
log_file = 'logs/sample.log'
failed_attempts = 0
successful_attempts = 0

print(f'{program_name}')
print(f'Version: {version}')
print(f'Log file: {log_file}')

events = [
    'SUCCESS',
    'FAILED',
    'FAILED',
    'SUCCESS',
    'FAILED',
    'FAILED',
    'FAILED',
    'SUCCESS'
]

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
    # Calculate the failure rate
    if total_events == 0:
        return 0
    else:
        result = (failed_attempts / total_events) * 100
        return result

failure_rate = calculate_failure_rate(failed_attempts, total_events)
print(f'Failure rate: {failure_rate}%')

if failed_attempts <= 4:
    print('NORMAL')
elif failed_attempts <= 9:
    print('WARNING')
else:
    print('CRITICAL')

with open(log_file, 'r') as file:
    for line in file:
        print(line.strip())
