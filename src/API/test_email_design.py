from services.send_email import send_email

# Dados de teste para simular o email
job = {
    'filename': '2025 ARTs de julho a setembro_otimizado.parquet',
    'email': 'erikbatista1222@gmail.com'
}

summary = {
    'total_analyzed': 609236,
    'high_risk': 41119,
    'medium_risk': 220425,
    'low_risk': 347692
}

results_url = "http://localhost:3000/results/7cda34cf-4029-4657-a5a1-ed203421f8f2"

subject = f"VIA - Análise Concluída: {job['filename']}"

# Template HTML moderno para o email (mesmo template atualizado)
body = f"""
<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Análise Concluída - VIA</title>
</head>
<body style="margin: 0; padding: 0; font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; background-color: #f5f5f5;">
    <div style="max-width: 600px; margin: 0 auto; background-color: white; box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);">
        
        <!-- Header -->
        <div style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); padding: 30px 20px; text-align: center;">
            <div style="background-color: rgba(255, 255, 255, 0.2); border-radius: 50%; width: 60px; height: 60px; margin: 0 auto 15px; display: flex; align-items: center; justify-content: center;">
                <span style="color: white; font-size: 24px; font-weight: bold;">✓</span>
            </div>
            <h1 style="color: white; margin: 0; font-size: 24px; font-weight: 600;">Análise Concluída!</h1>
            <p style="color: rgba(255, 255, 255, 0.9); margin: 8px 0 0 0; font-size: 16px;">Sua análise foi processada com sucesso</p>
        </div>
        
        <!-- Content -->
        <div style="padding: 30px 20px;">
            
            <!-- Greeting -->
            <p style="color: #333; font-size: 16px; line-height: 1.6; margin: 0 0 20px 0;">
                Olá! 👋<br>
                Sua análise do arquivo <strong>{job['filename']}</strong> foi concluída com sucesso.
            </p>
            
            <!-- Results Summary Card -->
            <div style="background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%); border-radius: 12px; padding: 20px; margin: 25px 0; color: white;">
                <h2 style="margin: 0 0 15px 0; font-size: 18px; font-weight: 600; display: flex; align-items: center;">
                    📊 Resumo dos Resultados
                </h2>
                <div style="display: grid; gap: 12px;">
                    <div style="background: rgba(255, 255, 255, 0.2); border-radius: 8px; padding: 12px; display: flex; justify-content: space-between; align-items: center;">
                        <span style="font-weight: 500;">Total analisado:</span>
                        <span style="font-weight: bold; font-size: 18px;">{summary.get('total_analyzed', 0):,} ARTs</span>
                    </div>
                    <div style="background: rgba(255, 255, 255, 0.2); border-radius: 8px; padding: 12px; display: flex; justify-content: space-between; align-items: center;">
                        <span style="font-weight: 500;">🔴 Alto risco:</span>
                        <span style="font-weight: bold; font-size: 16px;">{summary.get('high_risk', 0):,}</span>
                    </div>
                    <div style="background: rgba(255, 255, 255, 0.2); border-radius: 8px; padding: 12px; display: flex; justify-content: space-between; align-items: center;">
                        <span style="font-weight: 500;">🟡 Médio risco:</span>
                        <span style="font-weight: bold; font-size: 16px;">{summary.get('medium_risk', 0):,}</span>
                    </div>
                    <div style="background: rgba(255, 255, 255, 0.2); border-radius: 8px; padding: 12px; display: flex; justify-content: space-between; align-items: center;">
                        <span style="font-weight: 500;">🟢 Baixo risco:</span>
                        <span style="font-weight: bold; font-size: 16px;">{summary.get('low_risk', 0):,}</span>
                    </div>
                </div>
            </div>
            
            <!-- Call to Action -->
            <div style="text-align: center; margin: 30px 0;">
                <a href="{results_url}" style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; text-decoration: none; padding: 15px 30px; border-radius: 8px; font-weight: 600; font-size: 16px; display: inline-block; box-shadow: 0 4px 12px rgba(102, 126, 234, 0.4);">
                    🔍 Ver Resultados Detalhados
                </a>
            </div>
            
            <!-- Additional Info -->
            <div style="background-color: #f8f9fa; border-left: 4px solid #667eea; padding: 15px; border-radius: 0 8px 8px 0; margin: 25px 0;">
                <h3 style="margin: 0 0 8px 0; color: #333; font-size: 16px; font-weight: 600;">💾 Download dos Resultados</h3>
                <p style="margin: 0; color: #666; font-size: 14px;">
                    Você pode visualizar os resultados online ou baixar o arquivo CSV completo através do link acima.
                </p>
            </div>
            
            <!-- Next Steps -->
            <div style="background-color: #e8f4fd; border-left: 4px solid #3498db; padding: 15px; border-radius: 0 8px 8px 0; margin: 25px 0;">
                <h3 style="margin: 0 0 8px 0; color: #2c3e50; font-size: 16px; font-weight: 600;">🎯 Próximos Passos</h3>
                <ul style="margin: 0; padding-left: 20px; color: #34495e; font-size: 14px;">
                    <li>Analise os resultados de alto e médio risco</li>
                    <li>Use os filtros para focar em casos específicos</li>
                    <li>Adicione ARTs ao itinerário para visitas</li>
                    <li>Baixe o relatório para análises offline</li>
                </ul>
            </div>
            
        </div>
        
        <!-- Footer -->
        <div style="background-color: #2c3e50; color: white; padding: 20px; text-align: center; border-radius: 0 0 8px 8px;">
            <p style="margin: 0 0 10px 0; font-size: 16px; font-weight: 600;">
                Sistema VIA - Análise de Fraudes em ARTs
            </p>
            <p style="margin: 0; font-size: 14px; color: #bdc3c7;">
                Este é um email automático. Em caso de dúvidas, entre em contato com o suporte.
            </p>
        </div>
        
    </div>
</body>
</html>
""".strip()

# Envia o email de teste
print("Enviando email de teste com novo design...")
result = send_email(job['email'], subject, body)

if result:
    print("✅ Email enviado com sucesso!")
else:
    print("❌ Falha ao enviar email.")