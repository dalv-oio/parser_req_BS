# Parser (requests + BeautifulSoup4)
_This is a command-line website parser written in Python. It collects product data (name, price, specifications, color, memory, etc.) using requests and BeautifulSoup. It supports error handling and saves to JSON/CSV._

## Features
- Product data collection
    - Full product name
    - Color
    - Storage capacity
    - Manufacturer
    - Regular price
    - Promotional price (if any)
    - All product photos. Photos and links to photos are collected and saved in a list.
    - Product code
    - Number of reviews
    - Screen size
    - Display resolution
    - Product specifications. All specifications are on the tab. Specifications are collected as a dictionary.


## Technology Stack

-   Backend:
    -   Python programming language;
    -   Django framework ;
    -   PostgreSQL database (Django ORM).
    -   Requests + BeautifulSoup4 + lxml

## Environment Variables

### To run this project, you will need to add the following environment variables:
- SECRET_KEY=
- ALLOWED_HOSTS=
- DEBUG=
- MEDIA_ROOT=
- STATIC_ROOT=

- POSTGRES_DB=
- POSTGRES_USER=
- POSTGRES_PASSWORD=
- POSTGRES_HOST=
- POSTGRES_PORT=

> Look at the .env.example

### ADD in PARSER_REQ_BS / my_apps / parser / management / commands / run_purser.py : 
- url = "product page"
- headers = 


## Getting Started

To get started with the project, follow these steps:

> **Note:** Don't forget about environment variables

1. Clone the repository:
    ```
    git clone https://github.com/dalv-oio/parser_req_BS.git
    ```

2. Go to the project directory:

    ```
    cd parser_req_BS
    ```

3. Install the required dependencies:
    ```
    pip install -r requirements.txt
    ```

4. Set up the database connection and configurations according to the selected database engine. Apply migrations
    ```
    python manage.py migrate
    ```

5. Run the Django development server:
    ```
    python manage.py run_parser
    ```

## SOCIAL
<div align="center">
<a href="https://t.me/your_infoVL">
    <img src="https://img.shields.io/badge/Telegram-2CA5E0?style=for-the-badge&logo=telegram&logoColor=white" alt="Telegram">
</a>

<a href="mailto:your.email@gmail.com">
    <img src="https://img.shields.io/badge/Email-0078D4?style=for-the-badge&logo=gmail&logoColor=white" alt="Email">
</a>

<a href="https://github.com/dalv-oio">
    <img src="https://img.shields.io/badge/GitHub-dalv--oio-181717?style=for-the-badge&logo=github&logoColor=white" alt="GitHub">
</a>
</div>