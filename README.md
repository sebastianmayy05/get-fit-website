# Get-FIT-website-front-end
this is the front end code for the get FIT website

<img width="1162" height="806" alt="image" src="https://github.com/user-attachments/assets/e73ff4a3-7255-4777-a694-5e2be3f5fed3" />
<img width="1182" height="812" alt="image" src="https://github.com/user-attachments/assets/20fb80e1-e371-4a73-a5ce-314c5f6a74ba" />

## Features
The front end features:
* a map of the Clemente Center Gym, with color-coding for each area
* an account username creation feature
* an input section for personal information such as weight
* a translator between user-input date-time and epoch time
* get requests to the back-end to store user information
* a live update system that allows users to track their goals
* a live update system that allows users to record workouts and dietary inputs
* a history system that allows users to view their previous workouts and meals

## Installation
To install the automated test suite
```bash
py -m pip install pytest beautifulsoup4 playwright
py -m playwright install chromium
```
## Usage
**start a local web server**
```bash
py -m http.server 5500
```
**in a second terminal**
```bash
py -m pytest tests/
```
## Contributions
Sebastian - front end code and website

James - README file, automated test suite
