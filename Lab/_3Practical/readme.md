## **Objective(s):**
1. To understand the basic structure of an HTML document.
2. To design a personal webpage using HTML elements.
3. To apply CSS properties for styling and creating a responsive webpage.
4. To use JavaScript to add interactivity through a simple button toggle.
5. To create About, Skills, and Contact sections on a personal webpage.

## **Outcome**
After completing this practical, students will be able to:
1. Create a webpage using HTML.
2. Apply CSS styling to webpage elements.
3. Design a responsive webpage that adjusts to different screen sizes.
4. Implement basic JavaScript functionality to handle button interactions.
5. Develop a personal webpage containing About, Skills, and Contact sections.

## **Problem Statement:**
Design a responsive personal webpage with sections for About, Skills, and Contact, using HTML for structure, CSS for styling and JavaScript for a simple button toggle.

## **Background Study:**

### 1. Introduction to Web Development

Web development involves creating websites and web applications that run in a web browser.

The three fundamental technologies used in this practical are:

| Technology | Purpose |
|---|---|
| HTML | Defines the structure and content of a webpage |
| CSS | Controls the appearance, layout, and styling of a webpage |
| JavaScript | Adds interactivity and dynamic behavior to a webpage |

These technologies work together to create interactive and user-friendly websites.

### 2. HTML (HyperText Markup Language)

HTML is the standard markup language used to create the structure of webpages. It uses elements represented by tags to define different parts of a webpage.

**Basic HTML document structure:**

```html
<!DOCTYPE html>
<html>
<head>
    <title>My Personal Website</title>
</head>
<body>
    <h1>Welcome to My Website</h1>
    <p>This is my personal webpage.</p>
</body>
</html>
```

**Explanation of important HTML tags:**

| Tag | Purpose |
|---|---|
| `<!DOCTYPE html>` | Declares the document as HTML5 |
| `<html>` | Root element of an HTML document |
| `<head>` | Contains page information and metadata |
| `<title>` | Defines the browser tab title |
| `<body>` | Contains visible webpage content |
| `<h1>` to `<h6>` | Defines headings |
| `<p>` | Defines a paragraph |
| `<div>` | Groups elements into a block |
| `<a>` | Creates a hyperlink |
| `<button>` | Creates a clickable button |
| `<section>` | Defines a section of webpage content |

### 3. HTML Sections

A personal webpage can be divided into different sections to organize information.

**About Section**

The About section introduces the person. It may contain:
- Name
- Educational background
- Short introduction
- Personal interests

Example:

```html
<section id="about">
    <h2>About Me</h2>
    <p>Hello! I am a computer engineering student.</p>
</section>
```

**Skills Section**

The Skills section displays technical or personal skills.

Example:

```html
<section id="skills">
    <h2>My Skills</h2>
    <ul>
        <li>HTML</li>
        <li>CSS</li>
        <li>JavaScript</li>
        <li>Python</li>
    </ul>
</section>
```

**Contact Section**

The Contact section provides information through which visitors can contact the person.

Example:

```html
<section id="contact">
    <h2>Contact Me</h2>
    <p>Email: student@example.com</p>
</section>
```

### 4. CSS (Cascading Style Sheets)

CSS is used to control the appearance and layout of HTML elements.

CSS can be used to:
- Change text color and background color.
- Set font size and font family.
- Add margins and padding.
- Create borders and shadows.
- Arrange elements using layout techniques.
- Make webpages responsive.

**CSS syntax:**

```css
selector {
    property: value;
}
```

Example:

```css
h1 {
    color: blue;
    text-align: center;
}
```

Here:
- `h1` is the selector.
- `color` is the property.
- `blue` is the value.

**Common CSS properties:**

| Property | Purpose |
|---|---|
| `color` | Sets text color |
| `background-color` | Sets background color |
| `font-size` | Sets text size |
| `font-family` | Sets the font |
| `margin` | Sets space outside an element |
| `padding` | Sets space inside an element |
| `border` | Adds a border |
| `border-radius` | Rounds the corners |
| `width` | Sets element width |
| `text-align` | Aligns text |

### 5. CSS Selectors

CSS selectors identify which HTML elements should receive styling.

**Element selector:**

```css
p {
    color: gray;
}
```

**Class selector:**

```css
.card {
    background-color: white;
}
```

**ID selector:**

```css
#about {
    padding: 20px;
}
```

- Element selectors target HTML tags.
- Class selectors target elements with a particular class name.
- ID selectors target an element with a particular ID.

### 6. Responsive Web Design

Responsive web design is an approach used to create webpages that adjust their layout according to the screen size and device.

A responsive webpage should work properly on:
- Desktop computers
- Laptops
- Tablets
- Mobile phones

CSS provides the `@media` rule to apply different styles for different screen sizes.

Example:

```css
.container {
    width: 80%;
    margin: auto;
}

@media (max-width: 600px) {
    .container {
        width: 95%;
    }
}
```

In this example, the container uses 80% width normally and 95% width when the screen width is 600 pixels or less.

The viewport meta tag is also important for responsive webpages:

```html
<meta name="viewport" content="width=device-width, initial-scale=1.0">
```

### 7. JavaScript

JavaScript is a programming language used to make webpages interactive.

It can be used to:
- Respond to button clicks.
- Change webpage content.
- Show or hide elements.
- Validate form input.
- Modify HTML and CSS dynamically.

**Example:**

```html
<button onclick="showMessage()">Click Me</button>

<script>
function showMessage() {
    alert("Welcome to my website!");
}
</script>
```

When the user clicks the button, JavaScript executes the `showMessage()` function.

### 8. JavaScript DOM Manipulation

DOM stands for Document Object Model. It represents the HTML document as a structure that JavaScript can access and modify.

The `document.getElementById()` method selects an HTML element using its ID.

Example:

```html
<p id="message">Welcome!</p>

<button onclick="changeMessage()">Click Me</button>

<script>
function changeMessage() {
    document.getElementById("message").innerHTML =
        "Thank you for visiting!";
}
</script>
```

Here, JavaScript changes the content of the paragraph when the button is clicked.

### 9. JavaScript Button Toggle

A toggle button changes between two states when clicked.

For example:
- Show Details / Hide Details
- Read More / Read Less

The `classList.toggle()` method adds a CSS class if it is absent and removes it if it is already present.

Example:

```html
<p id="details" class="hidden">
    This is additional information.
</p>

<button onclick="toggleDetails()">Show Details</button>

<script>
function toggleDetails() {
    document.getElementById("details").classList.toggle("hidden");
}
</script>
```

CSS:

```css
.hidden {
    display: none;
}
```

This technique is used in the practical to show and hide additional information when a user clicks a button.

## **Algorithm**

1. Start the practical.
2. Create a project folder for the personal webpage.
3. Create an HTML file named `index.html`.
4. Create a CSS file named `style.css`.
5. Create a JavaScript file named `script.js`.
6. Write the basic HTML document structure.
7. Add a navigation section with links to About, Skills, and Contact.
8. Create the About section containing personal introduction details.
9. Create the Skills section containing a list of skills.
10. Create the Contact section containing contact information.
11. Link the external CSS file to the HTML document.
12. Apply CSS styling to headings, sections, buttons, and other elements.
13. Add CSS media queries to adjust the webpage layout for smaller screens.
14. Link the external JavaScript file to the HTML document.
15. Write a JavaScript function to toggle the visibility of additional information when a button is clicked.
16. Open the HTML file in a web browser.
17. Test the navigation links and button toggle functionality.
18. Check the webpage on different screen sizes.
19. Stop the practical.

## **Code**

### Step 1: Create the Project Structure

Create a folder named `Personal-Webpage` and create the following three files inside it:

```text
Personal-Webpage/
│
├── index.html
├── style.css
└── script.js
```

Each file has a specific responsibility:

| File | Responsibility |
|---|---|
| `index.html` | Defines the webpage structure |
| `style.css` | Defines the webpage appearance and responsive layout |
| `script.js` | Handles button toggle functionality |

### Step 2: HTML Code (`index.html`)

```html
<!DOCTYPE html>
<html lang="en">

<head>
    <meta charset="UTF-8">

    <!-- Makes the webpage responsive -->
    <meta name="viewport"
          content="width=device-width, initial-scale=1.0">

    <title>My Personal Webpage</title>

    <!-- Connect external CSS file -->
    <link rel="stylesheet" href="style.css">
</head>

<body>

    <!-- Header Section -->
    <header>
        <h1>My Personal Webpage</h1>

        <!-- Navigation Menu -->
        <nav>
            <a href="#about">About</a>
            <a href="#skills">Skills</a>
            <a href="#contact">Contact</a>
        </nav>
    </header>

    <!-- Main Content -->
    <main>

        <!-- About Section -->
        <section id="about" class="card">
            <h2>About Me</h2>

            <p>
                Hello! My name is John.
                I am an engineering student interested
                in programming and web development.
            </p>

            <p id="moreInfo" class="hidden">
                I enjoy learning new technologies,
                solving programming problems, and
                developing useful applications.
            </p>

            <!-- Button to show or hide additional information -->
            <button id="toggleButton"
                    onclick="toggleDetails()">
                Read More
            </button>
        </section>

        <!-- Skills Section -->
        <section id="skills" class="card">
            <h2>My Skills</h2>

            <ul>
                <li>HTML</li>
                <li>CSS</li>
                <li>JavaScript</li>
                <li>Python</li>
                <li>Problem Solving</li>
            </ul>
        </section>

        <!-- Contact Section -->
        <section id="contact" class="card">
            <h2>Contact Me</h2>

            <p>Email: john@example.com</p>
            <p>Phone: +91 9876543210</p>
            <p>Location: India</p>
        </section>

    </main>

    <!-- Footer Section -->
    <footer>
        <p>© 2026 My Personal Webpage</p>
    </footer>

    <!-- Connect external JavaScript file -->
    <script src="script.js"></script>

</body>
</html>
```

**Explanation:**

- `<header>` defines the top section of the webpage.
- `<nav>` contains navigation links.
- `<main>` contains the main webpage content.
- `<section>` divides the webpage into About, Skills, and Contact sections.
- `<a>` creates navigation links to the corresponding section IDs.
- `<button>` creates the Read More button.
- `<footer>` defines the bottom section of the webpage.
- The CSS and JavaScript files are connected using `<link>` and `<script>`.

### Step 3: CSS Code (`style.css`)

```css
/* Apply basic styling to the entire webpage */
* {
    box-sizing: border-box;
}

body {
    margin: 0;
    font-family: Arial, sans-serif;
    background-color: #f4f6f8;
    color: #333;
}

/* Header styling */
header {
    background-color: #1e3a5f;
    color: white;
    text-align: center;
    padding: 25px;
}

/* Navigation styling */
nav {
    margin-top: 15px;
}

nav a {
    color: white;
    text-decoration: none;
    margin: 0 15px;
    font-weight: bold;
}

/* Navigation hover effect */
nav a:hover {
    color: #ffd166;
}

/* Main content layout */
main {
    width: 80%;
    max-width: 900px;
    margin: 25px auto;
}

/* Card styling for each section */
.card {
    background-color: white;
    padding: 25px;
    margin-bottom: 20px;
    border-radius: 10px;
    box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
}

/* Section headings */
h2 {
    color: #1e3a5f;
}

/* Skills list */
ul {
    line-height: 2;
}

/* Button styling */
button {
    background-color: #1e3a5f;
    color: white;
    border: none;
    padding: 10px 18px;
    border-radius: 5px;
    cursor: pointer;
}

/* Button hover effect */
button:hover {
    background-color: #315b88;
}

/* Hide additional information initially */
.hidden {
    display: none;
}

/* Footer styling */
footer {
    background-color: #1e3a5f;
    color: white;
    text-align: center;
    padding: 15px;
}

/* Responsive design for smaller screens */
@media (max-width: 600px) {

    main {
        width: 95%;
    }

    header {
        padding: 15px;
    }

    nav a {
        display: inline-block;
        margin: 8px;
    }

    .card {
        padding: 18px;
    }
}
```

**Explanation:**

- `background-color` changes the background color.
- `font-family` sets the text font.
- `margin` creates space outside an element.
- `padding` creates space inside an element.
- `border-radius` creates rounded corners.
- `box-shadow` adds a shadow effect.
- `:hover` applies styling when the mouse pointer moves over an element.
- `display: none` hides an element.
- `@media` applies CSS rules when the screen width matches the specified condition.

### Step 4: JavaScript Code (`script.js`)

```javascript
// Function to show or hide additional information
function toggleDetails() {

    // Select the additional information paragraph
    let details = document.getElementById("moreInfo");

    // Select the button
    let button = document.getElementById("toggleButton");

    // Toggle the hidden class
    details.classList.toggle("hidden");

    // Change button text based on visibility
    if (details.classList.contains("hidden")) {
        button.innerText = "Read More";
    }
    else {
        button.innerText = "Read Less";
    }
}
```

**Explanation:**

1. `function toggleDetails()` defines a JavaScript function.
2. `document.getElementById()` selects an HTML element using its ID.
3. `classList.toggle("hidden")` adds or removes the `hidden` CSS class.
4. `classList.contains("hidden")` checks whether the element currently has the `hidden` class.
5. `innerText` changes the text displayed on the button.

When the user clicks **Read More**, additional information becomes visible and the button text changes to **Read Less**. Clicking it again hides the information.

### Step 5: Run the Webpage

1. Save all three files in the same folder.
2. Open the `index.html` file in a web browser.
3. Check that all three sections are visible.
4. Click the About, Skills, and Contact navigation links.
5. Click the Read More button to display additional information.
6. Click Read Less to hide the additional information.
7. Resize the browser window or open the webpage on a mobile device to check its responsive layout.

### Expected Result

The webpage should display:
- A header with the webpage title and navigation links.
- An About section containing personal information.
- A Skills section containing a list of skills.
- A Contact section containing contact details.
- A JavaScript button that shows and hides additional information.
- A responsive layout that adjusts to smaller screen sizes.

The practical is completed successfully when the webpage displays all three sections, the navigation links work, the button toggle functions correctly, and the layout adjusts to different screen sizes.