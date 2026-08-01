import re

with open('portfolio-details-sentiment.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Replace technologies with badges
new_project_info = """              <ul class="list-unstyled">
                <li class="mb-3"><i class="bi bi-folder text-primary me-2"></i> <strong>Category:</strong> Machine Learning / Web App</li>
                <li class="mb-3"><i class="bi bi-database text-primary me-2"></i> <strong>Dataset:</strong> 2,313 tourist reviews (Google Maps & Twitter)</li>
                <li class="mb-3"><i class="bi bi-graph-up text-primary me-2"></i> <strong>Best Accuracy:</strong> 
                  <span class="badge bg-success">85.3% (ID)</span>
                  <span class="badge bg-info text-dark">81.9% (EN)</span>
                </li>
                <li class="mb-3"><i class="bi bi-code-slash text-primary me-2"></i> <strong>Technologies:</strong><br>
                  <div class="mt-2" style="gap: 5px; display: flex; flex-wrap: wrap;">
                    <span class="badge bg-secondary">Python</span>
                    <span class="badge bg-secondary">Flask</span>
                    <span class="badge bg-secondary">Scikit-learn</span>
                    <span class="badge bg-secondary">Random Forest</span>
                    <span class="badge bg-secondary">TF-IDF</span>
                    <span class="badge bg-secondary">Pandas</span>
                    <span class="badge bg-secondary">MySQL</span>
                    <span class="badge bg-secondary">HTML</span>
                    <span class="badge bg-secondary">CSS</span>
                    <span class="badge bg-secondary">JavaScript</span>
                  </div>
                </li>
              </ul>"""

content = re.sub(r'<ul>\s*<li><strong>Category</strong>.*?</ul>', new_project_info, content, flags=re.DOTALL)

with open('portfolio-details-sentiment.html', 'w', encoding='utf-8') as f:
    f.write(content)
