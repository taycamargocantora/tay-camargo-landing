import re

with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

# 1. Update button mobile CSS
content = content.replace(
"""      .button {
        width: 100%;
        min-height: 48px;
        padding: 0 18px;
        font-size: 0.82rem;
        letter-spacing: 0.02em;
        white-space: nowrap;
      }""",
"""      .button {
        width: 100%;
        min-height: 54px;
        padding: 0 18px;
        font-size: 0.88rem;
        letter-spacing: 0.02em;
        white-space: nowrap;
      }""")

# 2. Update .cards mobile CSS
content = content.replace(
"""      .cards {
        grid-template-columns: repeat(2, minmax(0, 1fr));
        gap: 12px;
      }

      .occasion {
        padding: 10px;
        border-radius: 18px;
      }

      .occasion-media {
        height: 88px;
        border-radius: 14px;
      }""",
"""      .cards {
        display: flex;
        overflow-x: auto;
        scroll-snap-type: x mandatory;
        gap: 12px;
        padding-bottom: 16px;
        margin: 0 -20px;
        padding-left: 20px;
        padding-right: 20px;
      }
      .cards::-webkit-scrollbar {
        display: none;
      }

      .occasion {
        flex: 0 0 85%;
        scroll-snap-align: center;
        padding: 16px;
        border-radius: 20px;
      }

      .occasion-media {
        height: 140px;
        border-radius: 14px;
      }""")

# 3. Update .audio-grid mobile CSS
content = content.replace(
"""      .audio-grid {
        grid-template-columns: repeat(3, minmax(0, 1fr));
        gap: 10px;
        align-items: stretch;
      }""",
"""      .audio-grid {
        grid-template-columns: 1fr;
        gap: 12px;
      }""")

# 4. Insert new Pricing CSS before </style>
pricing_css = """
    /* --- PRICING SECTION --- */
    .pricing-section {
      padding: 60px 0;
      background: linear-gradient(180deg, rgba(255, 248, 240, 0.4), rgba(255, 242, 230, 0.8));
    }
    .pricing-header {
      text-align: center;
      margin-bottom: 40px;
    }
    .pricing-header h2 {
      font-size: clamp(2.5rem, 5vw, 3.8rem);
      margin-bottom: 16px;
    }
    .pricing-header p {
      max-width: 600px;
      margin: 0 auto 24px;
      font-size: 1.08rem;
      line-height: 1.7;
      color: var(--text-soft);
    }
    .pricing-features-list {
      display: flex;
      flex-wrap: wrap;
      justify-content: center;
      gap: 16px;
      list-style: none;
      padding: 0;
      margin: 0 auto;
      max-width: 700px;
    }
    .pricing-features-list li {
      background: rgba(255, 255, 255, 0.6);
      padding: 8px 16px;
      border-radius: 99px;
      font-size: 0.92rem;
      color: var(--accent-deep);
      border: 1px solid rgba(185, 109, 62, 0.15);
      display: flex;
      align-items: center;
      gap: 8px;
    }
    .pricing-grid {
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 24px;
      margin-top: 40px;
      align-items: start;
    }
    .pricing-card {
      background: #fff;
      border-radius: 30px;
      padding: 36px 28px;
      border: 1px solid rgba(151, 95, 59, 0.12);
      box-shadow: 0 16px 40px rgba(145, 91, 58, 0.06);
      display: flex;
      flex-direction: column;
      height: 100%;
      position: relative;
      transition: transform 0.25s ease, box-shadow 0.25s ease;
    }
    .pricing-card:hover {
      transform: translateY(-6px);
      box-shadow: 0 24px 50px rgba(145, 91, 58, 0.12);
    }
    .pricing-card.featured {
      background: linear-gradient(180deg, #fffaf5, #fff5eb);
      border: 2px solid var(--accent-light);
      box-shadow: 0 20px 48px rgba(185, 109, 62, 0.15);
      transform: scale(1.02);
    }
    .pricing-card.featured:hover {
      transform: scale(1.02) translateY(-6px);
    }
    .featured-badge {
      position: absolute;
      top: -14px;
      left: 50%;
      transform: translateX(-50%);
      background: var(--accent);
      color: #fff;
      font-size: 0.75rem;
      font-weight: 700;
      text-transform: uppercase;
      letter-spacing: 0.08em;
      padding: 6px 16px;
      border-radius: 99px;
      box-shadow: 0 4px 12px rgba(185, 109, 62, 0.3);
      white-space: nowrap;
    }
    .plan-icon {
      font-size: 2rem;
      margin-bottom: 12px;
    }
    .plan-title {
      font-size: 1.4rem;
      font-weight: 700;
      color: var(--accent-deep);
      text-transform: uppercase;
      letter-spacing: 0.05em;
      margin: 0 0 8px;
    }
    .plan-price {
      font-family: "Cormorant Garamond", serif;
      font-size: 2.8rem;
      font-weight: 600;
      color: var(--text);
      line-height: 1;
      margin-bottom: 16px;
    }
    .plan-desc {
      font-size: 0.95rem;
      color: var(--text-soft);
      line-height: 1.6;
      margin-bottom: 24px;
    }
    .plan-list {
      list-style: none;
      padding: 0;
      margin: 0 0 30px;
      flex: 1;
    }
    .plan-list li {
      font-size: 0.9rem;
      color: var(--text);
      line-height: 1.5;
      margin-bottom: 12px;
      display: flex;
      align-items: flex-start;
      gap: 10px;
    }
    .plan-list li::before {
      content: "✓";
      color: var(--accent);
      font-weight: 700;
    }
    .plan-ideal {
      font-size: 0.85rem;
      font-style: italic;
      color: var(--text-soft);
      margin-bottom: 24px;
      padding-top: 16px;
      border-top: 1px dashed rgba(185, 109, 62, 0.2);
    }
    .plan-action {
      margin-top: auto;
      text-align: center;
    }
    .express-banner {
      background: linear-gradient(135deg, #fff1e6 0%, #ffe4cc 100%);
      border-radius: 24px;
      padding: 30px 40px;
      margin-top: 50px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 30px;
      border: 1px solid rgba(185, 109, 62, 0.2);
      box-shadow: 0 12px 30px rgba(185, 109, 62, 0.08);
    }
    .express-content h3 {
      font-size: 1.6rem;
      color: var(--accent-deep);
      margin-bottom: 10px;
      display: flex;
      align-items: center;
      gap: 10px;
    }
    .express-content p {
      font-size: 0.95rem;
      color: var(--text-soft);
      line-height: 1.6;
      margin: 0;
    }
    .express-price {
      text-align: right;
      min-width: 180px;
    }
    .express-price strong {
      display: block;
      font-size: 1.8rem;
      font-family: "Cormorant Garamond", serif;
      color: var(--accent-deep);
      line-height: 1.1;
    }
    .express-price span {
      font-size: 0.8rem;
      color: var(--text-soft);
      text-transform: uppercase;
      letter-spacing: 0.05em;
      font-weight: 700;
    }
    .pricing-footer {
      text-align: center;
      margin-top: 60px;
    }
    .pricing-footer h3 {
      font-size: 2rem;
      margin-bottom: 16px;
    }
    .pricing-footer p {
      font-size: 1.1rem;
      color: var(--text-soft);
      max-width: 600px;
      margin: 0 auto;
      line-height: 1.7;
    }

    @media (max-width: 1080px) {
      .pricing-grid {
        grid-template-columns: 1fr 1fr;
      }
      .express-banner {
        flex-direction: column;
        text-align: center;
        padding: 30px;
      }
      .express-price {
        text-align: center;
      }
    }
    @media (max-width: 720px) {
      .pricing-section {
        padding: 40px 0;
      }
      .pricing-grid {
        grid-template-columns: 1fr;
      }
      .pricing-card.featured {
        transform: scale(1);
      }
      .pricing-card.featured:hover {
        transform: translateY(-4px);
      }
      .pricing-header h2 {
        font-size: clamp(2.2rem, 8vw, 2.8rem);
      }
      .express-content h3 {
        justify-content: center;
      }
    }
"""

if "/* --- PRICING SECTION --- */" not in content:
    content = content.replace("</style>", pricing_css + "\n  </style>")

# 5. Insert Pricing HTML after #previas section
pricing_html = """
      <section id="planos" class="pricing-section">
        <div class="container">
          <div class="pricing-header">
            <p class="eyebrow">Planos e Valores</p>
            <h2>Música Personalizada com Cantora Profissional</h2>
            <p>Transformamos a sua história, seus sentimentos e momentos especiais em uma música única, criada especialmente para você.</p>
            <ul class="pricing-features-list">
              <li>✨ Letra personalizada</li>
              <li>🎙️ Gravação profissional</li>
              <li>🎼 Produção completa</li>
              <li>🎚️ Mix & Master</li>
              <li>❤️ História eternizada</li>
            </ul>
          </div>

          <div class="pricing-grid">
            <!-- Plano Essencial -->
            <div class="pricing-card">
              <div class="plan-icon">🎵</div>
              <h3 class="plan-title">Plano Essencial</h3>
              <div class="plan-price">R$ 199,90</div>
              <p class="plan-desc">Uma música especial, emocionante e personalizada para contar os momentos mais importantes da sua história.</p>
              <ul class="plan-list">
                <li>Música de até 1 minuto e 30 segundos</li>
                <li>Letra criada especialmente a partir da sua história</li>
                <li>Gravação com cantora profissional</li>
                <li>Produção musical completa, mixagem e masterização</li>
                <li>Entrega em MP3</li>
                <li>Prazo: até 10 dias úteis</li>
              </ul>
              <div class="plan-ideal">Ideal para quem deseja uma homenagem curta, emocionante e inesquecível.</div>
              <div class="plan-action">
                <a href="#" class="button primary js-whatsapp-submit" data-whatsapp-number="5511916609867">Quero este plano</a>
              </div>
            </div>

            <!-- Plano Especial -->
            <div class="pricing-card featured">
              <div class="featured-badge">Mais Escolhido • Melhor Custo-Benefício</div>
              <div class="plan-icon">⭐</div>
              <h3 class="plan-title">Plano Especial</h3>
              <div class="plan-price">R$ 299,90</div>
              <p class="plan-desc">Mais tempo para transformar detalhes, lembranças e sentimentos da sua história em uma música ainda mais completa.</p>
              <ul class="plan-list">
                <li>Música de até 2 minutos e 30 segundos</li>
                <li>Letra totalmente personalizada</li>
                <li>Gravação com cantora profissional</li>
                <li>Produção musical completa, mixagem e masterização</li>
                <li>Arquivos finais em MP3 + WAV</li>
                <li>Prioridade na produção</li>
                <li>Prazo: até 7 dias úteis</li>
              </ul>
              <div class="plan-ideal">Ideal para contar sua história com mais detalhes e emoção.</div>
              <div class="plan-action">
                <a href="#" class="button primary js-whatsapp-submit" data-whatsapp-number="5511916609867">Quero este plano</a>
              </div>
            </div>

            <!-- Plano Premium -->
            <div class="pricing-card">
              <div class="plan-icon">💎</div>
              <h3 class="plan-title">Plano Premium</h3>
              <div class="plan-price">R$ 449,90</div>
              <p class="plan-desc">Sua história por inteiro. Para histórias que merecem ser contadas sem a preocupação de caber em poucos minutos.</p>
              <ul class="plan-list">
                <li>Duração livre, conforme a necessidade da composição</li>
                <li>Letra totalmente personalizada e mais completa</li>
                <li>Gravação com cantora profissional</li>
                <li>Produção musical completa, mixagem e masterização</li>
                <li>Arquivos finais em MP3 + WAV (alta qualidade)</li>
                <li>Prioridade máxima na produção</li>
                <li>Prazo: até 5 dias úteis</li>
              </ul>
              <div class="plan-ideal">Conte sua história sem se preocupar com o tamanho. Cada detalhe importante eternizado.</div>
              <div class="plan-action">
                <a href="#" class="button primary js-whatsapp-submit" data-whatsapp-number="5511916609867">Quero este plano</a>
              </div>
            </div>
          </div>

          <!-- Entrega Expressa -->
          <div class="express-banner">
            <div class="express-content">
              <h3>⚡ Precisa da sua música com urgência?</h3>
              <p>Deixou para a última hora ou tem uma data especial chegando?<br>Adicione a opção <strong>Entrega Expressa</strong> ao seu pedido. Seu projeto recebe prioridade especial para ficar pronto a tempo.</p>
              <p style="font-size: 0.8rem; margin-top: 10px; opacity: 0.8;">* Serviço sujeito à disponibilidade da agenda de produção e da cantora.</p>
            </div>
            <div class="express-price">
              <span>Adicional de</span>
              <strong>R$ 100,00</strong>
              <span style="color: var(--accent); margin-top: 4px; display: block;">🚀 Em até 48 horas</span>
            </div>
          </div>

          <div class="pricing-footer">
            <h3>🎙️ Uma produção feita por pessoas, para emocionar pessoas.</h3>
            <p>Sua história ganha letra, melodia e a interpretação de uma cantora de verdade, trazendo sentimento e personalidade para cada música.<br><br><strong>Escolha o plano ideal e transforme sua história em uma música que poderá ser ouvida para sempre. ❤️</strong></p>
          </div>
        </div>
      </section>
"""

# Find the end of #previas section and insert pricing html
match = re.search(r'(</section>\s*)(<!--\s*Contatos\s*-->|\s*<section id="contato")', content)
if match and 'id="planos"' not in content:
    insertion_point = match.start(1) + len("</section>\n")
    content = content[:insertion_point] + pricing_html + content[insertion_point:]

with open("index.html", "w", encoding="utf-8") as f:
    f.write(content)

print("Patch applied successfully.")
