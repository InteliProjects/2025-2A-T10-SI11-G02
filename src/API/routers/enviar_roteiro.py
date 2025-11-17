from fastapi import APIRouter
from services.conn import Conn
from services.send_email import send_email
from datetime import datetime
from fastapi import Body

router = APIRouter()
@router.post("/enviar-roteiro")
async def enviar_roteiro(
    arts: list[int] = Body(..., embed=True),
    email: str = Body(..., embed=True)
):
    #printar body completo
    body = Body(..., embed=True)
    conn = Conn()
    format_strings = ','.join(['%s'] * len(arts))
    query = f"SELECT * FROM arts WHERE NR_ART IN ({format_strings})"
    result = conn.run_query(query, tuple(arts))
    mes_ano = datetime.now().strftime("%m/%Y")
    
    if result:
        # Formata o corpo do e-mail como texto legível
        def make_html_table(arts, titulo="Roteiro de ARTs - CREA", subtitulo="Roteiro de campo do fiscal"):
            import html
            # Cores e estilos reutilizáveis
            brand_bg = "#1a237e"
            brand_text = "#ffffff"
            zebra_even = "#f2f4fa"
            zebra_odd  = "#ffffff"
            border = "#1a237e"
            text = "#1b1f3b"

            # Wrapper para centralizar e limitar largura (bom em desktop e OK no mobile)
            html_parts = []
            html_parts.append(f'''
        <table role="presentation" cellpadding="0" cellspacing="0" border="0" width="100%" style="background:{zebra_odd};padding:0;margin:0;">
        <tr>
            <td align="center" style="padding:16px;">
            <table role="presentation" cellpadding="0" cellspacing="0" border="0" width="100%" style="max-width:760px;background:#ffffff;border:1px solid {border};border-radius:8px;overflow:hidden;">
                <!-- Header / faixa -->
                <tr>
                <td style="background:{brand_bg};color:{brand_text};padding:16px 20px;font-family:Arial,Helvetica,sans-serif;">
                    <div style="font-size:18px;font-weight:bold;line-height:1.2;">{html.escape(titulo)}</div>
                    <div style="font-size:12px;opacity:0.9;margin-top:4px;">{html.escape(subtitulo)}</div>
                </td>
                </tr>

                <!-- Nota superior -->
                <tr>
                <td style="padding:12px 20px;font-family:Arial,Helvetica,sans-serif;color:{text};font-size:12px;line-height:1.4;">
                    <strong>Dica rápida:</strong> confirme endereço/UF no sistema antes da visita. Itens em azul são cabeçalhos fixos do roteiro.
                </td>
                </tr>

                <!-- Tabela principal -->
                <tr>
                <td style="padding:0 20px 16px 20px;">
                    <table cellpadding="0" cellspacing="0" border="0" width="100%" style="border-collapse:collapse;">
                    <tr>
                        <th align="left" style="background:{brand_bg};color:#ffffff;border:1px solid {border};padding:10px 8px;font-family:Arial,Helvetica,sans-serif;font-size:13px;">CREA-SP</th>
                        <th align="left" style="background:{brand_bg};color:#ffffff;border:1px solid {border};padding:10px 8px;font-family:Arial,Helvetica,sans-serif;font-size:13px;">Nº ART</th>
                        <th align="left" style="background:{brand_bg};color:#ffffff;border:1px solid {border};padding:10px 8px;font-family:Arial,Helvetica,sans-serif;font-size:13px;">Endereço da Obra</th>
                    </tr>
            ''')

            # Linhas (zebra manual para compatibilidade)
            for i, art in enumerate(arts):
                bg = zebra_even if i % 2 == 0 else zebra_odd
                creasp = html.escape(str(art.get("CREASP", "") or ""))
                nrart  = html.escape(str(art.get("NR_ART", "") or ""))
                end    = html.escape(str(art.get("ENDERECO_OBRA", "") or ""))
                cid    = html.escape(str(art.get("CIDADE_OBRA", "") or ""))
                uf     = html.escape(str(art.get("UF_OBRA", "") or ""))

                endereco_full = f"{end}"
                if cid or uf:
                    endereco_full += f" - {cid}" if cid else ""
                    endereco_full += f" - {uf}" if uf else ""

                html_parts.append(f'''
                    <tr>
                        <td style="background:{bg};border:1px solid {border};padding:9px 8px;font-family:Arial,Helvetica,sans-serif;font-size:13px;color:{text};">{creasp}</td>
                        <td style="background:{bg};border:1px solid {border};padding:9px 8px;font-family:Arial,Helvetica,sans-serif;font-size:13px;color:{text};">{nrart}</td>
                        <td style="background:{bg};border:1px solid {border};padding:9px 8px;font-family:Arial,Helvetica,sans-serif;font-size:13px;color:{text};word-break:break-word;">{endereco_full}</td>
                    </tr>
                ''')

            # Rodapé com legenda/observação
            html_parts.append(f'''
                    </table>
                </td>
                </tr>

                <tr>
                <td style="padding:12px 20px 16px 20px;font-family:Arial,Helvetica,sans-serif;color:{text};font-size:11px;line-height:1.4;background:#fafbff;border-top:1px solid {border};">
                    <strong>Legenda:</strong> CREA-SP: regional/unidade responsável · Nº ART: identificador da anotação · Endereço da obra: logradouro, cidade e UF.
                </td>
                </tr>
            </table>
            </td>
        </tr>
        </table>
        ''')

            return "".join(html_parts)

        if isinstance(result, list):
            body = make_html_table(result)
        else:
            body = make_html_table([result])
        print(f"Enviando roteiro para {email} com as arts: {arts}")
        send_email(email, f"Roteiro dia {mes_ano}", body)
        return {"message": f"Roteiro enviado para {email} com as arts: {arts}"}
    return {"message": "Nenhuma art encontrada ou consulta falhou"}