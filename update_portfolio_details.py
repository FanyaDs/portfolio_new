import re

# Read index.html for header
with open('index.html', 'r', encoding='utf-8') as f:
    index_content = f.read()

# Extract header
header_match = re.search(r'(<header id="header" class="header dark-background d-flex flex-column">.*?</header>)', index_content, re.DOTALL)
if header_match:
    header_content = header_match.group(1)
else:
    print("Could not find header in index.html")
    exit(1)

# Read portfolio-details-sentiment.html
with open('portfolio-details-sentiment.html', 'r', encoding='utf-8') as f:
    details_content = f.read()

# Replace header
details_content = re.sub(r'<header id="header" class="header dark-background d-flex flex-column">.*?</header>', header_content, details_content, flags=re.DOTALL)

# Replace Title
details_content = details_content.replace('<title>Portfolio Details - iPortfolio Bootstrap Template</title>', '<title>Sentiment Analysis Project - Portfolio Details</title>')

# Replace Swiper Slides
swiper_slides = """<div class="swiper-slide">
                  <img src="assets/img/portfolio/sentiment-analysis.jpg" alt="Sentiment Analysis Web App">
                </div>"""
details_content = re.sub(r'<div class="swiper-wrapper align-items-center">.*?</div>\s*<div class="swiper-pagination"></div>', f'<div class="swiper-wrapper align-items-center">\n{swiper_slides}\n</div>\n<div class="swiper-pagination"></div>', details_content, flags=re.DOTALL)

# Replace Project Information
project_info = """<h3>Project information</h3>
              <ul>
                <li><strong>Category</strong>: Machine Learning / Web App</li>
                <li><strong>Technologies</strong>: Python, Flask, Scikit-learn, Random Forest, TF-IDF, Pandas, MySQL, HTML, CSS, JavaScript</li>
                <li><strong>Dataset</strong>: 2,313 tourist reviews (Google Maps & Twitter)</li>
                <li><strong>Best Accuracy</strong>: 85.3% (ID), 81.9% (EN)</li>
              </ul>"""
details_content = re.sub(r'<h3>Project information</h3>.*?</ul>', project_info, details_content, flags=re.DOTALL)

# Replace Project Description
project_description = """<h2>Sentiment Analysis of Bali Beach Tourist Reviews</h2>
              <p><strong>Overview:</strong> Mengembangkan aplikasi web berbasis machine learning untuk menganalisis sentimen ulasan wisatawan terhadap destinasi pantai di Bali. Sistem mengumpulkan ulasan dari Google Maps dan Twitter (X), kemudian mengklasifikasikannya ke dalam kategori positif, netral, atau negatif menggunakan algoritma Random Forest.</p>
              <p><strong>Problem:</strong> Ribuan ulasan wisatawan di platform digital sulit dianalisis secara manual karena jumlahnya besar dan berbentuk teks tidak terstruktur. Dibutuhkan sistem yang mampu mengolah opini wisatawan menjadi informasi yang dapat membantu evaluasi kualitas destinasi wisata.</p>
              <p><strong>Solution:</strong> Membangun aplikasi web yang dapat melakukan preprocessing teks secara otomatis, mengekstraksi fitur menggunakan TF-IDF, dan melatih model Random Forest. Aplikasi ini dapat mengimpor dataset, mengklasifikasikan sentimen, dan menampilkan visualisasi hasil analisis.</p>
              <p><strong>Key Features:</strong></p>
              <ul>
                <li>User Authentication & Dataset Upload</li>
                <li>Text Preprocessing & TF-IDF Feature Extraction</li>
                <li>Random Forest Training & Sentiment Prediction</li>
                <li>Interactive Dashboard & Data Visualization</li>
                <li>CSV Batch Prediction & Single Sentence Prediction</li>
              </ul>"""
details_content = re.sub(r'<h2>Exercitationem repudiandae officiis neque suscipit</h2>.*?</p>', project_description, details_content, flags=re.DOTALL)


# Write back
with open('portfolio-details-sentiment.html', 'w', encoding='utf-8') as f:
    f.write(details_content)

print("Updated portfolio-details-sentiment.html")
