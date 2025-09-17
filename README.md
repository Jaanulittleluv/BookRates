Top Highest Rated Books from Goodreads
    This Python script scrapes a list of top books from Goodreads and saves them to a text file. It uses Selenium to handle dynamic web content and BeautifulSoup for parsing the HTML.

    Prerequisites
        Before running the script, ensure you have the following installed:
            Python 3.x
            Selenium: A web automation framework.
            BeautifulSoup4: A library for pulling data out of HTML and XML files.
            A web browser and its corresponding WebDriver: The script is configured for Chrome, so you will need to have Google Chrome installed along with its ChromeDriver.

        You can install the necessary Python libraries using pip:
            Bash: pip install selenium beautifulsoup4

        How to Run
            Open your terminal or command prompt.
            Navigate to the directory where you saved the file.
            Run the script using the following command:
            Bash:
                python scraper.py

            How It Works
                Browser Initialization: The script starts by launching an automated Chrome browser session.
                Page Navigation: It navigates to a specific Goodreads list page (in this case, "https://www.goodreads.com/list/show/153860").
                Dynamic Content Handling: Using WebDriverWait, the script waits for up to 10 seconds for the book titles to appear on the page, ensuring that all dynamic content is loaded before proceeding.
                HTML Parsing: The page's full HTML content is then passed to BeautifulSoup for parsing.
                Data Extraction: The script finds all elements with the class bookTitle, which correspond to the titles of the books.

            Output:
                It writes all the titles to a new file named TopBooks.txt, with each title on a new line.

            Output File
                After the script runs successfully, a file named TopBooks.txt will be created in the same directory, containing a list of the book titles.