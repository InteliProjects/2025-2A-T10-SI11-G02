//funçao de apoio que interpreta os valores retornados pelo modelo de machine learning, itera primeiro pelas até 3 classes do modelo de titulo_principal, depois analisa a resposta do modelo de distancia(probabilidade). Para cada classe do titulo_principal,  ver qual o titulo

export function interpretResponse(classe_original: string, classes_preditas: string[], probabilidades: number[], fraude_por_distancia: number) {
    let probabilidade_fraude = 0;

    classe_original = classe_original.toLowerCase().trim();
    // Remove the last character of the first word if it's a vowel
    const vogais = ['a', 'e', 'i', 'o', 'u'];
    const palavras = classe_original.split(' ');
    if (palavras[0].length > 0 && vogais.includes(palavras[0].slice(-1))) {
        palavras[0] = palavras[0].slice(0, -1);
    }
    // Se a segunda palavra for "mecânico", remover acento e última vogal
    if (palavras.length > 1 && palavras[1].normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase() === 'mecanico') {
        let segunda = palavras[1].normalize('NFD').replace(/[\u0300-\u036f]/g, ''); // remove acentos
        if (vogais.includes(segunda.slice(-1))) {
            segunda = segunda.slice(0, -1);
        }
        palavras[1] = segunda;
    }
    classe_original = palavras.join(' ');

    // se a classe original existir entre as classes preditas, atribui 100 - a probabilidade da classe predita para a probabilidade de fraude
    const index_classe_original = classes_preditas.findIndex(classe => classe.toLowerCase().trim() === classe_original);
    if (index_classe_original !== -1) {
        probabilidade_fraude = 100 - probabilidades[index_classe_original];
    } else {
        // atribbui como 100% a probabilidade de fraude
        probabilidade_fraude = 100;
    }

    const probabilidade_fraude_final = ((probabilidade_fraude * 3) + (fraude_por_distancia * 2))/5

    return probabilidade_fraude_final;
}