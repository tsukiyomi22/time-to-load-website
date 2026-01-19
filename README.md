**Time to Load Website**
==========================

Measure the time it takes for a website to load.

### Description

This Python project calculates the time it takes for a website to fully load. It uses the `requests` library to fetch the HTML of a webpage and measures the response time.

### Features

* Calculates the time it takes for a webpage to load
* Uses `requests` library for efficient HTTP requests
* Supports multiple websites via command-line input or configuration file
* Provides detailed statistics on loading times

### Installation

```bash
pip install -r requirements.txt
```

### Usage Examples

```python
# Run the script with a single website URL
python main.py https://www.example.com

# Run the script with multiple websites from a configuration file
python main.py --config config.json
```

### Running the Script

1. Clone the repository: `git clone https://github.com/your-username/time-to-load-website.git`
2. Install dependencies: `pip install -r requirements.txt`
3. Run the script: `python main.py <url>`

### Configuration File (config.json)

```json
{
    "websites": [
        {"url": "https://www.example.com", "timeout": 5000},
        {"url": "https://www.google.com", "timeout": 3000}
    ]
}
```
Note: Replace `<url>` with the URL of the website you want to measure, and `config.json` is an example configuration file.