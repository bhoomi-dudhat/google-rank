import requests
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet

# Replace with your Custom Search Engine ID and API Key
CSE_ID = '212be07eaf3614e70'
API_KEY = 'AIzaSyAD4WAd36_VfOM0GvfC3UjPFVXASUaGnuE'

def get_google_search_results(query):
    url = f'https://www.googleapis.com/customsearch/v1?q={query}&cx={CSE_ID}&key={API_KEY}'
    response = requests.get(url)
    if response.status_code == 200:
        return response.json()
    else:
        print(f"Error: {response.status_code}")
        return None

# Ask user for search query
query = input("Enter search keyword: ")
results = get_google_search_results(query)

if results:
    # Create PDF file
    pdf_filename = f"search_results_{query.replace(' ', '_')}.pdf"
    doc = SimpleDocTemplate(pdf_filename, pagesize=letter)
    styles = getSampleStyleSheet()
    elements = []

    # Add Title
    title = Paragraph(f"Google Search Results for: {query}", styles['Title'])
    elements.append(title)
    elements.append(Spacer(1, 12))

    # Add each search result to the PDF
    for i, item in enumerate(results.get('items', []), start=1):
        elements.append(Paragraph(f"{i}. {item['title']}", styles['Heading3']))
        elements.append(Paragraph(f"URL: <a href='{item['link']}'>{item['link']}</a>", styles['Normal']))
        elements.append(Paragraph(item['snippet'], styles['BodyText']))
        elements.append(Spacer(1, 12))

    # Build the PDF
    doc.build(elements)
    print(f"PDF created successfully: {pdf_filename}")
