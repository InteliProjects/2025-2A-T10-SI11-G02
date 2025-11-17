#!/usr/bin/env python3
"""
Gerador de arquivo de teste grande para verificar o sistema sem limites
"""

import pandas as pd
import random
from pathlib import Path

def generate_large_test_file(num_rows=100000, filename="test_large_file.csv"):
    """
    Gera um arquivo de teste grande com dados simulados
    
    Args:
        num_rows: Número de linhas a gerar
        filename: Nome do arquivo de saída
    """
    
    print(f"🔄 Gerando arquivo de teste com {num_rows:,} linhas...")
    
    # Dados base para variação
    cities = ['São Paulo', 'Rio de Janeiro', 'Belo Horizonte', 'Porto Alegre', 'Salvador', 
              'Brasília', 'Fortaleza', 'Recife', 'Curitiba', 'Manaus', 'Belém', 'Goiânia']
    
    states = ['SP', 'RJ', 'MG', 'RS', 'BA', 'DF', 'CE', 'PE', 'PR', 'AM', 'PA', 'GO']
    
    activities = [
        'Construção de edificação residencial unifamiliar',
        'Projeto estrutural de ponte rodoviária',
        'Instalação elétrica predial de baixa tensão',
        'Sistema de abastecimento de água potável',
        'Pavimentação asfáltica de via urbana',
        'Construção de muro de contenção em concreto',
        'Projeto de drenagem urbana e pluvial',
        'Instalação de sistema de esgoto sanitário',
        'Construção de galpão industrial metálico',
        'Projeto de paisagismo e jardinagem',
        'Reforma de edificação comercial',
        'Instalação de sistema de ar condicionado',
        'Projeto de estrutura metálica',
        'Construção de quadra poliesportiva',
        'Sistema de irrigação automatizada',
        'Projeto de fundação em estacas',
        'Instalação de sistema de segurança',
        'Construção de piscina residencial',
        'Projeto de sistema de energia solar',
        'Pavimentação com piso intertravado'
    ]
    
    titles = [
        'Obra Residencial', 'Infraestrutura', 'Elétrica', 'Hidráulica', 'Pavimentação',
        'Contenção', 'Drenagem', 'Saneamento', 'Industrial', 'Paisagismo',
        'Reforma', 'HVAC', 'Estrutural', 'Esportiva', 'Irrigação',
        'Fundação', 'Segurança', 'Aquática', 'Solar', 'Pavimento'
    ]
    
    # Gera dados
    data = []
    
    for i in range(num_rows):
        # Gera dados com algumas variações suspeitas para teste
        city_prof = random.choice(cities)
        city_obra = random.choice(cities)
        
        # 10% chance de distância suspeita (cidades muito distantes)
        if random.random() < 0.1:
            city_obra = random.choice(['Manaus', 'Belém', 'Boa Vista'])  # Cidades distantes
        
        activity = random.choice(activities)
        title = random.choice(titles)
        
        # 5% chance de texto suspeito
        if random.random() < 0.05:
            activity = "Atividade genérica sem especificação técnica adequada"
            title = "Genérico"
        
        row = {
            'NR_ART': f'ART{i+1:08d}',
            'OBSERVACAO_ART': activity,
            'TITULO_PRINCIPAL': title,
            'CEP_PROF': f'{random.randint(10000, 99999):05d}-{random.randint(100, 999):03d}',
            'CEP_OBRA': f'{random.randint(10000, 99999):05d}-{random.randint(100, 999):03d}',
            'CIDADE_PROF': city_prof,
            'CIDADE_OBRA': city_obra,
            'UF_PROF': random.choice(states),
            'UF_OBRA': random.choice(states),
            'VL_PAGO': round(random.uniform(800, 5000), 2),
            'DT_REGISTRO_ART': f'2024-{random.randint(1, 12):02d}-{random.randint(1, 28):02d}'
        }
        
        data.append(row)
        
        # Progress indicator
        if (i + 1) % 10000 == 0:
            print(f"   Gerado: {i+1:,} linhas...")
    
    # Cria DataFrame e salva
    df = pd.DataFrame(data)
    
    output_path = Path(filename)
    df.to_csv(output_path, index=False, encoding='utf-8-sig')
    
    file_size_mb = output_path.stat().st_size / (1024 * 1024)
    
    print(f"✅ Arquivo gerado com sucesso!")
    print(f"   📄 Arquivo: {output_path.absolute()}")
    print(f"   📊 Linhas: {len(df):,}")
    print(f"   💾 Tamanho: {file_size_mb:.1f} MB")
    print(f"   🎯 Pronto para teste do sistema assíncrono!")
    
    return str(output_path.absolute())

if __name__ == "__main__":
    import sys
    
    # Permite especificar número de linhas como parâmetro
    num_rows = 100000
    if len(sys.argv) > 1:
        try:
            num_rows = int(sys.argv[1])
        except ValueError:
            print("Uso: python generate_large_file.py [num_rows]")
            sys.exit(1)
    
    print("🚀 Gerador de Arquivo de Teste Grande")
    print("=" * 50)
    
    filename = f"test_large_{num_rows}.csv"
    generate_large_test_file(num_rows, filename)
    
    print(f"\n💡 Para testar:")
    print(f"   1. Faça upload deste arquivo no frontend")
    print(f"   2. Verifique se o sistema detecta como arquivo grande")
    print(f"   3. Use processamento assíncrono")
    print(f"   4. Acompanhe o progresso na página de resultados")