import re

with open('portfolio-details-sentiment.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Replace the Swiper wrapper to include both images
swiper_slides_new = """<div class="swiper-slide">
                  <img src="assets/img/portfolio/sentiment-analysis.jpg" alt="Sentiment Analysis Web App Landing Page">
                </div>
                <div class="swiper-slide">
                  <img src="assets/img/portfolio/sentiment-dashboard.png" alt="Sentiment Analysis Dashboard Metrics">
                </div>"""

content = re.sub(
    r'<div class="swiper-wrapper align-items-center">.*?</div>\n<div class="swiper-pagination"></div>',
    f'<div class="swiper-wrapper align-items-center">\n{swiper_slides_new}\n</div>\n<div class="swiper-pagination"></div>',
    content,
    flags=re.DOTALL
)

# Extract portfolio-info and portfolio-description
portfolio_info_match = re.search(r'(<div class="portfolio-info".*?</div>)\s*<div class="portfolio-description"', content, re.DOTALL)
portfolio_info = portfolio_info_match.group(1) if portfolio_info_match else ""

# Replace the layout
new_layout = f"""
        <div class="row gy-4">

          <div class="col-lg-8">
            <div class="portfolio-details-slider swiper init-swiper">
              <script type="application/json" class="swiper-config">
                {{
                  "loop": true,
                  "speed": 600,
                  "autoplay": {{
                    "delay": 5000
                  }},
                  "slidesPerView": "auto",
                  "pagination": {{
                    "el": ".swiper-pagination",
                    "type": "bullets",
                    "clickable": true
                  }}
                }}
              </script>
              <div class="swiper-wrapper align-items-center">
{swiper_slides_new}
              </div>
              <div class="swiper-pagination"></div>
            </div>
          </div>

          <div class="col-lg-4">
{portfolio_info}
          </div>

        </div>

        <div class="row gy-4 mt-4">
          <div class="col-lg-12">
            <div class="portfolio-description" data-aos="fade-up" data-aos-delay="300">
              <h2 class="mb-4" style="font-size: 32px; font-weight: 700; color: var(--heading-color);">Sentiment Analysis of Bali Beach Tourist Reviews</h2>
              
              <div class="card border-0 shadow-sm mb-4" style="background-color: var(--surface-color);">
                <div class="card-body p-4">
                  <h4 class="card-title fw-bold text-primary mb-3"><i class="bi bi-info-circle me-2"></i>Overview</h4>
                  <p class="card-text text-muted" style="line-height: 1.8;">
                    Mengembangkan aplikasi web berbasis machine learning untuk menganalisis sentimen ulasan wisatawan terhadap destinasi pantai di Bali. Sistem mengumpulkan ulasan dari Google Maps dan Twitter (X), kemudian mengklasifikasikannya ke dalam kategori positif, netral, atau negatif menggunakan algoritma Random Forest.
                  </p>
                </div>
              </div>

              <div class="row mb-4">
                <div class="col-md-6">
                  <div class="card border-0 shadow-sm h-100" style="background-color: var(--surface-color);">
                    <div class="card-body p-4">
                      <h4 class="card-title fw-bold text-danger mb-3"><i class="bi bi-exclamation-triangle me-2"></i>Problem</h4>
                      <p class="card-text text-muted" style="line-height: 1.8;">
                        Ribuan ulasan wisatawan di platform digital sulit dianalisis secara manual karena jumlahnya besar dan berbentuk teks tidak terstruktur. Dibutuhkan sistem yang mampu mengolah opini wisatawan menjadi informasi yang dapat membantu evaluasi kualitas destinasi wisata.
                      </p>
                    </div>
                  </div>
                </div>
                <div class="col-md-6 mt-4 mt-md-0">
                  <div class="card border-0 shadow-sm h-100" style="background-color: var(--surface-color);">
                    <div class="card-body p-4">
                      <h4 class="card-title fw-bold text-success mb-3"><i class="bi bi-lightbulb me-2"></i>Solution</h4>
                      <p class="card-text text-muted" style="line-height: 1.8;">
                        Membangun aplikasi web yang dapat melakukan preprocessing teks secara otomatis, mengekstraksi fitur menggunakan TF-IDF, dan melatih model Random Forest. Aplikasi ini mengklasifikasikan sentimen dan menampilkan visualisasi hasil analisis secara interaktif.
                      </p>
                    </div>
                  </div>
                </div>
              </div>

              <div class="card border-0 shadow-sm" style="background-color: var(--surface-color);">
                <div class="card-body p-4">
                  <h4 class="card-title fw-bold text-primary mb-3"><i class="bi bi-star me-2"></i>Key Features</h4>
                  <div class="row">
                    <div class="col-md-6">
                      <ul class="list-unstyled text-muted" style="line-height: 2;">
                        <li><i class="bi bi-check-circle-fill text-success me-2"></i> User Authentication & Dataset Upload</li>
                        <li><i class="bi bi-check-circle-fill text-success me-2"></i> Text Preprocessing & TF-IDF Extraction</li>
                        <li><i class="bi bi-check-circle-fill text-success me-2"></i> Interactive Dashboard & Data Visualization</li>
                      </ul>
                    </div>
                    <div class="col-md-6">
                      <ul class="list-unstyled text-muted" style="line-height: 2;">
                        <li><i class="bi bi-check-circle-fill text-success me-2"></i> Random Forest Training & Sentiment Prediction</li>
                        <li><i class="bi bi-check-circle-fill text-success me-2"></i> CSV Batch Prediction</li>
                        <li><i class="bi bi-check-circle-fill text-success me-2"></i> Single Sentence Prediction</li>
                      </ul>
                    </div>
                  </div>
                </div>
              </div>

            </div>
          </div>
        </div>
"""

# Replace the entire row containing slider, info, and description
content = re.sub(r'<div class="row gy-4">\s*<div class="col-lg-8">.*?</div>\s*</div>', new_layout, content, flags=re.DOTALL)

with open('portfolio-details-sentiment.html', 'w', encoding='utf-8') as f:
    f.write(content)
