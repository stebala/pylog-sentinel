import re
import ipaddress
from datetime import datetime

FAILED_SSH_PATTERN = r'Failed password for (?:invalid user )?(\S+) from (\S+) port (\d+)'
ACCEPTED_SSH_PATTERN = r'Accepted password for (\S+) from (\S+) port (\d+)'
SYSLOG_TIMESTAMP_PATTERN = r'^([A-Z][a-z]{2}\s+\d{1,2}\s+\d{2}:\d{2}:\d{2})'

def is_valid_ip(ip_text):
    try:
        ipaddress.ip_address(ip_text)
        return True
    except ValueError:
        return False

def parse_timestamp(line):
    match = re.search(SYSLOG_TIMESTAMP_PATTERN, line)
    if not match:
        return None
    
    raw_ts = f'{datetime.now().year} {match.group(1)}'
    try:
        dt = datetime.strptime(raw_ts, '%Y %b %d %H:%M:%S')
        return dt.isoformat()
    except ValueError:
        return None

def parse_ssh_line(line):
    match = re.search(FAILED_SSH_PATTERN, line)
    timestamp = parse_timestamp(line)
    if match:
        ip = match.group(2)
        if not is_valid_ip(ip):
            return None
        return {
            'timestamp': timestamp,
            'status': 'FAILED',
            'user': match.group(1),
            'ip': ip,
            'port': int(match.group(3)),
        }

    match = re.search(ACCEPTED_SSH_PATTERN, line)
    if match:
        ip = match.group(2)
        if not is_valid_ip(ip):
            return None
        return {
            'timestamp': timestamp,
            'status': 'SUCCESS',
            'user': match.group(1),
            'ip': ip,
            'port': int(match.group(3)),
        }

    return None

sample_lines = [
    'Dec 22 09:14:03 web-01 sshd[1842]: Failed password for root from 203.0.113.45 port 51234 ssh2',
    'Dec 22 09:14:18 web-01 sshd[1845]: Failed password for invalid user admin from 198.51.100.22 port 40212 ssh2',
    'Dec 22 09:15:02 web-01 sshd[1850]: Accepted password for stefano from 192.168.1.50 port 54321 ssh2',
    'Dec 22 09:16:00 web-01 CRON[1901]: session opened for user root',
    'Dec 22 09:17:10 web-01 sshd[1910]: Failed password for root from 999.999.1.1 port 50000 ssh2',
    'Dec 22 09:18:05 web-01 sshd[1915]: Failed password for invalid user test from 2001:db8::10 port 44123 ssh2',
]

for line in sample_lines:
    event = parse_ssh_line(line)
    if event:
        print(event) 