import re

with open('index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Pattern to find the MLOps portfolio item and update the details link
pattern = r'(<h4>Machine Learning &amp; MLOps Pipeline</h4>.*?<a href="[^"]*" title="Machine Learning &amp; MLOps Pipeline".*?</a>\s*)<a href="https://github.com/FanyaDs" title="GitHub" class="details-link" target="_blank" rel="noopener"><i class="bi bi-github"></i></a>'
replacement = r'\1<a href="portfolio-details-mlops.html" title="More Details" class="details-link"><i class="bi bi-link-45deg"></i></a>'

new_content = re.sub(pattern, replacement, content, flags=re.DOTALL)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(new_content)
