import requests
from datetime import datetime
from typing import Optional
import logging

# Set up logging configuration
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def measure_website_load_time(url: str) -> Optional[float]:
    """
    Measure the time it takes to load a website.

    Args:
        url (str): The URL of the website to test.

    Returns:
        float: The load time in seconds, or None if an error occurs.
    """

    # Initialize start and end times
    start_time = datetime.now()
    try:
        # Send a HEAD request to the URL to get the headers without downloading the content
        response = requests.head(url)
        
        # Check for successful response
        if response.status_code != 200:
            logger.error(f"Failed to load website: {response.status_code}")
            return None
        
        # Calculate the load time
        end_time = datetime.now()
        load_time = (end_time - start_time).total_seconds()
        return load_time
    
    except requests.RequestException as e:
        logger.error(f"Error measuring website load time: {e}")
        return None

def main():
    """
    Measure the load time of a website and print the result.
    """

    # Example usage
    url = "https://www.example.com"
    load_time = measure_website_load_time(url)
    
    if load_time is not None:
        logger.info(f"Website loaded in {load_time:.2f} seconds")
    else:
        logger.error("Failed to measure website load time")

if __name__ == "__main__":
    main()