import re

with open('portfolio-details-mlops.html', 'r', encoding='utf-8') as f:
    content = f.read()

github_url = "https://github.com/FanyaDs/FanyaDs-Workflow-CI_Eka-Fanya-Yohana-Dasilva"
new_github_item = f"""<li class="mb-3"><i class="bi bi-github text-primary me-2"></i> <strong>GitHub:</strong> <a href="{github_url}" target="_blank" rel="noopener">View Repository</a></li>"""

# We'll insert it right after the Status list item
content = re.sub(
    r'(<li class="mb-3"><i class="bi bi-check-circle text-primary me-2"></i> <strong>Status:</strong> <span class="badge bg-success">Production Ready</span></li>)', 
    r'\1\n                ' + new_github_item, 
    content
)

# And add a button below the technologies
button_html = f"""<div class="mt-4 pt-3 border-top">
                  <a href="{github_url}" target="_blank" rel="noopener" class="btn btn-primary w-100 fw-bold shadow-sm" style="background-color: var(--accent-color); border-color: var(--accent-color);">
                    <i class="bi bi-github me-2"></i> Source Code
                  </a>
                </div>"""

content = re.sub(
    r'(<span class="badge bg-secondary">Grafana</span>\s*</div>\s*</li>\s*</ul>)',
    r'\1\n                ' + button_html,
    content
)

with open('portfolio-details-mlops.html', 'w', encoding='utf-8') as f:
    f.write(content)
