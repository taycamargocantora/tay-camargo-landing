import re

with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

# 1. Move #planos
planos_regex = re.compile(r'(<section id="planos" class="pricing-section">.*?</section>\n)', re.DOTALL)
planos_match = planos_regex.search(content)
if planos_match:
    planos_html = planos_match.group(1)
    # Remove from current location
    content = content.replace(planos_html, '')
    
    # Insert before #ocasioes
    ocasioes_index = content.find('<section id="ocasioes">')
    content = content[:ocasioes_index] + planos_html + content[ocasioes_index:]

# 2. Modify buttons in #planos
content = content.replace(
    '''<a href="#" class="button primary js-whatsapp-submit" data-whatsapp-number="5511916609867">Quero este plano</a>''',
    '''<a href="#" class="button primary js-plan-select">Quero este plano</a>'''
)
# We need to add data-plan attributes. Since they are replaced universally above, we'll do it more precisely
content = content.replace(
    '''<h3 class="plan-title">Plano Essencial</h3>\n              <div class="plan-price">R$ 199,90</div>\n              <p class="plan-desc">Uma música especial, emocionante e personalizada para contar os momentos mais importantes da sua história.</p>\n              <ul class="plan-list">\n                <li>Música de até 1 minuto e 30 segundos</li>\n                <li>Letra criada especialmente a partir da sua história</li>\n                <li>Gravação com cantora profissional</li>\n                <li>Produção musical completa, mixagem e masterização</li>\n                <li>Entrega em MP3</li>\n                <li>Prazo: até 10 dias úteis</li>\n              </ul>\n              <div class="plan-ideal">Ideal para quem deseja uma homenagem curta, emocionante e inesquecível.</div>\n              <div class="plan-action">\n                <a href="#" class="button primary js-plan-select">Quero este plano</a>''',
    '''<h3 class="plan-title">Plano Essencial</h3>\n              <div class="plan-price">R$ 199,90</div>\n              <p class="plan-desc">Uma música especial, emocionante e personalizada para contar os momentos mais importantes da sua história.</p>\n              <ul class="plan-list">\n                <li>Música de até 1 minuto e 30 segundos</li>\n                <li>Letra criada especialmente a partir da sua história</li>\n                <li>Gravação com cantora profissional</li>\n                <li>Produção musical completa, mixagem e masterização</li>\n                <li>Entrega em MP3</li>\n                <li>Prazo: até 10 dias úteis</li>\n              </ul>\n              <div class="plan-ideal">Ideal para quem deseja uma homenagem curta, emocionante e inesquecível.</div>\n              <div class="plan-action">\n                <a href="#" class="button primary js-plan-select" data-plan="Plano Essencial (R$ 199,90)">Quero este plano</a>'''
)

content = content.replace(
    '''<h3 class="plan-title">Plano Especial</h3>\n              <div class="plan-price">R$ 299,90</div>\n              <p class="plan-desc">Mais tempo para transformar detalhes, lembranças e sentimentos da sua história em uma música ainda mais completa.</p>\n              <ul class="plan-list">\n                <li>Música de até 2 minutos e 30 segundos</li>\n                <li>Letra totalmente personalizada</li>\n                <li>Gravação com cantora profissional</li>\n                <li>Produção musical completa, mixagem e masterização</li>\n                <li>Arquivos finais em MP3 + WAV</li>\n                <li>Prioridade na produção</li>\n                <li>Prazo: até 7 dias úteis</li>\n              </ul>\n              <div class="plan-ideal">Ideal para contar sua história com mais detalhes e emoção.</div>\n              <div class="plan-action">\n                <a href="#" class="button primary js-plan-select">Quero este plano</a>''',
    '''<h3 class="plan-title">Plano Especial</h3>\n              <div class="plan-price">R$ 299,90</div>\n              <p class="plan-desc">Mais tempo para transformar detalhes, lembranças e sentimentos da sua história em uma música ainda mais completa.</p>\n              <ul class="plan-list">\n                <li>Música de até 2 minutos e 30 segundos</li>\n                <li>Letra totalmente personalizada</li>\n                <li>Gravação com cantora profissional</li>\n                <li>Produção musical completa, mixagem e masterização</li>\n                <li>Arquivos finais em MP3 + WAV</li>\n                <li>Prioridade na produção</li>\n                <li>Prazo: até 7 dias úteis</li>\n              </ul>\n              <div class="plan-ideal">Ideal para contar sua história com mais detalhes e emoção.</div>\n              <div class="plan-action">\n                <a href="#" class="button primary js-plan-select" data-plan="Plano Especial (R$ 299,90)">Quero este plano</a>'''
)

content = content.replace(
    '''<h3 class="plan-title">Plano Premium</h3>\n              <div class="plan-price">R$ 449,90</div>\n              <p class="plan-desc">Sua história por inteiro. Para histórias que merecem ser contadas sem a preocupação de caber em poucos minutos.</p>\n              <ul class="plan-list">\n                <li>Duração livre, conforme a necessidade da composição</li>\n                <li>Letra totalmente personalizada e mais completa</li>\n                <li>Gravação com cantora profissional</li>\n                <li>Produção musical completa, mixagem e masterização</li>\n                <li>Arquivos finais em MP3 + WAV (alta qualidade)</li>\n                <li>Prioridade máxima na produção</li>\n                <li>Prazo: até 5 dias úteis</li>\n              </ul>\n              <div class="plan-ideal">Conte sua história sem se preocupar com o tamanho. Cada detalhe importante eternizado.</div>\n              <div class="plan-action">\n                <a href="#" class="button primary js-plan-select">Quero este plano</a>''',
    '''<h3 class="plan-title">Plano Premium</h3>\n              <div class="plan-price">R$ 449,90</div>\n              <p class="plan-desc">Sua história por inteiro. Para histórias que merecem ser contadas sem a preocupação de caber em poucos minutos.</p>\n              <ul class="plan-list">\n                <li>Duração livre, conforme a necessidade da composição</li>\n                <li>Letra totalmente personalizada e mais completa</li>\n                <li>Gravação com cantora profissional</li>\n                <li>Produção musical completa, mixagem e masterização</li>\n                <li>Arquivos finais em MP3 + WAV (alta qualidade)</li>\n                <li>Prioridade máxima na produção</li>\n                <li>Prazo: até 5 dias úteis</li>\n              </ul>\n              <div class="plan-ideal">Conte sua história sem se preocupar com o tamanho. Cada detalhe importante eternizado.</div>\n              <div class="plan-action">\n                <a href="#" class="button primary js-plan-select" data-plan="Plano Premium (R$ 449,90)">Quero este plano</a>'''
)

# 3. Modify Express Banner
express_html_old = """<span style="color: var(--accent); margin-top: 4px; display: block;">🚀 Em até 48 horas</span>
            </div>
          </div>"""
express_html_new = """<span style="color: var(--accent); margin-top: 4px; display: block; margin-bottom: 14px;">🚀 Em até 48 horas</span>
              <button class="button secondary js-express-toggle" style="font-size: 0.8rem; min-height: 40px; padding: 0 16px;">Adicionar Urgência</button>
            </div>
          </div>"""
content = content.replace(express_html_old, express_html_new)

# 4. Add CSS for selected state and express toggle
css_injection = """
    .pricing-card.is-selected {
      border-color: var(--accent);
      box-shadow: 0 0 0 4px rgba(185, 109, 62, 0.2);
    }
    .express-banner.is-active {
      background: linear-gradient(135deg, #ffe4cc 0%, #ffcda3 100%);
      border-color: var(--accent);
    }
    .js-express-toggle.is-active {
      background: var(--accent);
      color: white;
      border-color: var(--accent);
    }
"""
content = content.replace("</style>", css_injection + "</style>")

# 5. Modify Javascript
js_old = """        return lines.join("\\n").trim();
      };"""
js_new = """        lines.push("");
        lines.push("*PLANO ESCOLHIDO*");
        lines.push(window.selectedPlan || "Nenhum plano selecionado");
        lines.push("");
        lines.push("*ENTREGA EXPRESSA*");
        lines.push(window.isExpress ? "Sim (+ R$ 100,00)" : "Não");

        return lines.join("\\n").trim();
      };"""
content = content.replace(js_old, js_new)

js_logic = """
      window.selectedPlan = "";
      window.isExpress = false;

      const planButtons = document.querySelectorAll(".js-plan-select");
      const expressToggle = document.querySelector(".js-express-toggle");
      const expressBanner = document.querySelector(".express-banner");
      const ocasioesSection = document.querySelector("#ocasioes");

      planButtons.forEach(btn => {
        btn.addEventListener("click", (e) => {
          e.preventDefault();
          window.selectedPlan = btn.dataset.plan;
          
          document.querySelectorAll(".pricing-card").forEach(card => card.classList.remove("is-selected"));
          btn.closest(".pricing-card").classList.add("is-selected");

          if (ocasioesSection) {
            ocasioesSection.scrollIntoView({ behavior: "smooth", block: "start" });
          }
        });
      });

      if (expressToggle) {
        expressToggle.addEventListener("click", (e) => {
          e.preventDefault();
          window.isExpress = !window.isExpress;
          expressToggle.classList.toggle("is-active", window.isExpress);
          if (expressBanner) expressBanner.classList.toggle("is-active", window.isExpress);
          expressToggle.textContent = window.isExpress ? "Urgência Adicionada ✓" : "Adicionar Urgência";
        });
      }
"""
content = content.replace("})();\n  </script>", js_logic + "    })();\n  </script>")

with open("index.html", "w", encoding="utf-8") as f:
    f.write(content)

print("Patch applied successfully.")
