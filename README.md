# Pylog Sentinel

A lightweight Python CLI tool for analyzing authentication logs, detecting suspicious IP activity, and exporting structured JSON security reports.

Built as a portfolio project focused on SOC/cybersecurity workflows, modular code, and data validation.

## Features

- **CLI input handling** via `sys.argv` with clear usage and `FileNotFoundError` handling
- **Input validation** for log lines (skips malformed entries, invalid statuses, and invalid IPv4 addresses with `[WARNING]` messages)
- **Metrics calculation**: total events, successful/failed attempts, and failure rate percentage
- **IP threat detection**: counts failed attempts per source IP
- **Severity classification** (`NORMAL`, `WARNING`, `CRITICAL`) for both overall failures and individual IPs
- **Automated reporting**: saves timestamped JSON reports inside `reports/` (standard library only, no external dependencies)

## Project Structure

```text
pylog-sentinel/
├── logs/
│   └── sample.log      # Sample authentication log
├── reports/            # Generated timestamped JSON reports
├── .gitignore
├── LICENSE
├── main.py             # CLI log analyzer
└── README.md
```

## Requirements

- Python 3.x (uses only standard library modules: `sys`, `json`, `os`, `datetime`)

## Usage

Run the script from the terminal passing the path to a log file:

```bash
python3 main.py logs/sample.log
```

### Expected Log Format

Each line should contain at least 5 space-separated fields, with the status (`SUCCESS` or `FAILED`) as the 3rd field and the IP address (`ip=<IPv4>`) as the 5th field. Invalid lines are skipped automatically.

### Severity Levels

| Failed Attempts | Severity   |
| :-------------- | :--------- |
| 0 – 4           | `NORMAL`   |
| 5 – 9           | `WARNING`  |
| 10+             | `CRITICAL` |

## Example Output

**Terminal:**

```text
---Pylog Sentinel---
---Version: 0.1---
Log file: logs/sample.log
Total events: 8
Successful attempts: 3
Failed attempts: 5
[WARNING] Failure rate: 62.5%
--- IP Threat Detection ---
[WARNING] 192.0.2.25 - 5 failed attempts
[INFO] Report saved to reports/report_YYYY-MM-DD_HH-MM-SS.json
```

**JSON report (`reports/report_YYYY-MM-DD_HH-MM-SS.json`):**

```json
{
    "program": "Pylog Sentinel",
    "version": "0.1",
    "log_file": "logs/sample.log",
    "total_events": 8,
    "successful_attempts": 3,
    "failed_attempts": 5,
    "failure_rate": 62.5,
    "severity": "WARNING",
    "failed_ips": {
        "192.0.2.25": 5
    }
}
```

## Roadmap

- [x] Core log parsing with status and IPv4 validation
- [x] Severity classification and IP threat detection
- [x] Timestamped JSON report export to `reports/`
- [x] Dynamic CLI file selection with `sys.argv`
- [ ] Interactive visualization dashboard using Streamlit

## License

This project is licensed under the [MIT License](LICENSE).

