import re

with open('portfolio-details-sentiment.html', 'r', encoding='utf-8') as f:
    content = f.read()

swiper_slides_new = """<div class="swiper-slide">
                  <img src="assets/img/portfolio/sentiment-analysis.jpg" alt="Sentiment Analysis Web App Landing Page">
                </div>
                <div class="swiper-slide">
                  <img src="assets/img/portfolio/sentiment-import.png" alt="Sentiment Analysis Import Dataset">
                </div>
                <div class="swiper-slide">
                  <img src="assets/img/portfolio/sentiment-dashboard2.png" alt="Sentiment Analysis Dashboard">
                </div>
                <div class="swiper-slide">
                  <img src="assets/img/portfolio/sentiment-preprocessing.png" alt="Sentiment Analysis Preprocessing">
                </div>
                <div class="swiper-slide">
                  <img src="assets/img/portfolio/sentiment-klasifikasi.png" alt="Sentiment Analysis Classification Setup">
                </div>
                <div class="swiper-slide">
                  <img src="assets/img/portfolio/sentiment-dashboard.png" alt="Sentiment Analysis Classification Result Dashboard">
                </div>
                <div class="swiper-slide">
                  <img src="assets/img/portfolio/sentiment-testing.png" alt="Sentiment Analysis Model Testing">
                </div>"""

content = re.sub(
    r'<div class="swiper-wrapper align-items-center">.*?</div>\n\s*<div class="swiper-pagination"></div>',
    f'<div class="swiper-wrapper align-items-center">\n{swiper_slides_new}\n              </div>\n              <div class="swiper-pagination"></div>',
    content,
    flags=re.DOTALL
)

with open('portfolio-details-sentiment.html', 'w', encoding='utf-8') as f:
    f.write(content)
