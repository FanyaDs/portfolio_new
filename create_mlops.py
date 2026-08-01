import re

with open('portfolio-details-mlops.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Replace title
content = content.replace("Sentiment Analysis Project - Portfolio Details", "End-to-End MLOps Pipeline - Portfolio Details")

# Replace images in slider
new_slider = """<div class="swiper-slide">
                  <img src="assets/img/portfolio/app-1.jpg" alt="MLOps Pipeline Architecture">
                </div>
                <div class="swiper-slide">
                  <img src="assets/img/portfolio/mlops-dashboard.png" alt="Grafana Real-time Monitoring Dashboard">
                </div>"""
content = re.sub(r'<div class="swiper-wrapper align-items-center">.*?</div>', f'<div class="swiper-wrapper align-items-center">\n{new_slider}\n              </div>', content, flags=re.DOTALL)

# Replace project info
new_info = """<ul class="list-unstyled">
                <li class="mb-3"><i class="bi bi-folder text-primary me-2"></i> <strong>Category:</strong> Machine Learning / DevOps</li>
                <li class="mb-3"><i class="bi bi-diagram-3 text-primary me-2"></i> <strong>Focus:</strong> Automated ML Lifecycle</li>
                <li class="mb-3"><i class="bi bi-check-circle text-primary me-2"></i> <strong>Status:</strong> <span class="badge bg-success">Production Ready</span></li>
                <li class="mb-3"><i class="bi bi-code-slash text-primary me-2"></i> <strong>Technologies:</strong><br>
                  <div class="mt-2" style="gap: 5px; display: flex; flex-wrap: wrap;">
                    <span class="badge bg-secondary">Python</span>
                    <span class="badge bg-secondary">Scikit-learn</span>
                    <span class="badge bg-secondary">MLflow</span>
                    <span class="badge bg-secondary">Docker</span>
                    <span class="badge bg-secondary">GitHub Actions</span>
                    <span class="badge bg-secondary">Prometheus</span>
                    <span class="badge bg-secondary">Grafana</span>
                  </div>
                </li>
              </ul>"""
content = re.sub(r'<ul class="list-unstyled">.*?</ul>', new_info, content, flags=re.DOTALL)

# Replace project description title
content = content.replace("Sentiment Analysis of Bali Beach Tourist Reviews", "End-to-End MLOps Pipeline")

# Replace Overview
content = re.sub(r'<div class="card-body p-4">\s*<h4 class="card-title fw-bold text-primary mb-3"><i class="bi bi-info-circle me-2"></i>Overview</h4>\s*<p class="card-text text-muted" style="line-height: 1.8;">.*?</p>\s*</div>', 
                 r'<div class="card-body p-4">\n                  <h4 class="card-title fw-bold text-primary mb-3"><i class="bi bi-info-circle me-2"></i>Overview</h4>\n                  <p class="card-text text-muted" style="line-height: 1.8;">\n                    Designed and implemented an end-to-end MLOps workflow to streamline the machine learning lifecycle. Automated model training, experiment tracking, containerized deployment, CI/CD pipelines, and system monitoring using industry-standard tools.\n                  </p>\n                </div>', content, flags=re.DOTALL)

# Replace Problem/Solution with Objectives/Results
content = re.sub(r'<div class="row mb-4">.*?</div>\s*</div>\s*</div>', 
                 r"""<div class="row mb-4">
                <div class="col-md-6">
                  <div class="card border-0 shadow-sm h-100" style="background-color: var(--surface-color);">
                    <div class="card-body p-4">
                      <h4 class="card-title fw-bold text-danger mb-3"><i class="bi bi-bullseye me-2"></i>Objectives</h4>
                      <ul class="list-unstyled text-muted" style="line-height: 1.8;">
                        <li><i class="bi bi-dot text-danger"></i> Automate the model training process</li>
                        <li><i class="bi bi-dot text-danger"></i> Ensure experiment reproducibility</li>
                        <li><i class="bi bi-dot text-danger"></i> Streamline model deployment</li>
                        <li><i class="bi bi-dot text-danger"></i> Enable real-time system monitoring</li>
                      </ul>
                    </div>
                  </div>
                </div>
                <div class="col-md-6 mt-4 mt-md-0">
                  <div class="card border-0 shadow-sm h-100" style="background-color: var(--surface-color);">
                    <div class="card-body p-4">
                      <h4 class="card-title fw-bold text-success mb-3"><i class="bi bi-trophy me-2"></i>Results</h4>
                      <ul class="list-unstyled text-muted" style="line-height: 1.8;">
                        <li><i class="bi bi-check2 text-success"></i> Fully automated & reproducible ML pipeline</li>
                        <li><i class="bi bi-check2 text-success"></i> All experiments tracked via MLflow</li>
                        <li><i class="bi bi-check2 text-success"></i> CI/CD reduced manual deployment work</li>
                        <li><i class="bi bi-check2 text-success"></i> Monitoring successfully detects performance issues</li>
                      </ul>
                    </div>
                  </div>
                </div>
              </div>""", content, flags=re.DOTALL)

# Replace Key Features
new_features = """<div class="card border-0 shadow-sm" style="background-color: var(--surface-color);">
                <div class="card-body p-4">
                  <h4 class="card-title fw-bold text-primary mb-3"><i class="bi bi-diagram-2 me-2"></i>Workflow & Key Features</h4>
                  <div class="row">
                    <div class="col-md-6">
                      <ul class="list-unstyled text-muted" style="line-height: 2;">
                        <li><i class="bi bi-check-circle-fill text-success me-2"></i> <strong>Data Preparation:</strong> Cleaning, feature engineering & splitting</li>
                        <li><i class="bi bi-check-circle-fill text-success me-2"></i> <strong>Model Training:</strong> Training ML models & evaluating metrics</li>
                        <li><i class="bi bi-check-circle-fill text-success me-2"></i> <strong>Experiment Tracking:</strong> MLflow for params, metrics, & versioning</li>
                      </ul>
                    </div>
                    <div class="col-md-6">
                      <ul class="list-unstyled text-muted" style="line-height: 2;">
                        <li><i class="bi bi-check-circle-fill text-success me-2"></i> <strong>Containerization:</strong> Docker for consistent environment</li>
                        <li><i class="bi bi-check-circle-fill text-success me-2"></i> <strong>CI/CD:</strong> GitHub Actions for automated build & deploy</li>
                        <li><i class="bi bi-check-circle-fill text-success me-2"></i> <strong>Monitoring:</strong> Prometheus & Grafana for real-time tracking</li>
                      </ul>
                    </div>
                  </div>
                </div>
              </div>"""
content = re.sub(r'<div class="card border-0 shadow-sm" style="background-color: var(--surface-color);">.*?</div>\s*</div>\s*</div>\s*</div>', new_features + "\n\n            </div>", content, flags=re.DOTALL)

with open('portfolio-details-mlops.html', 'w', encoding='utf-8') as f:
    f.write(content)
