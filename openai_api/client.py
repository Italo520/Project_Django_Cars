import os
import openai
from dotenv import load_dotenv

load_dotenv()

openai.api_key = os.getenv("OPENAI_API_KEY")


def get_car_ai_bio(model, brand, year):
    """
    Gera uma descrição persuasiva de venda para um carro usando a API de Chat da OpenAI
    com fallback inteligente para garantir alta disponibilidade no showroom.
    """
    if openai.api_key and openai.api_key.startswith("sk-"):
        prompt = (
            f"Crie uma descrição de venda curta e atrativa (máx 250 caracteres) para o carro {brand} {model} {year}. "
            f"Destaque características específicas e populares desse modelo. "
            f"Importante: não inclua preços ou qualquer símbolo de moeda."
        )

        try:
            response = openai.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {"role": "system", "content": "Você é um especialista em marketing de carros esportivos e de luxo."},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=80,
                temperature=0.7
            )

            texto_gerado = response.choices[0].message.content.strip()

            if texto_gerado.startswith('R$ '):
                return texto_gerado[3:]
            elif texto_gerado.startswith('R$'):
                return texto_gerado[2:]
            else:
                return texto_gerado

        except Exception as e:
            print(f"Fallback acionado (OpenAI error: {e})")

    # Fallback determinístico de alto padrão editorial para showroom automotivo
    fallbacks = {
        "Porsche": f"{brand} {model} {year}: Ícone de engenharia automotiva alemã. Performance dinâmica inigualável, precisão cirúrgica em curvas e refinamento esportivo inconfundível para pilotos exigentes.",
        "BMW": f"{brand} {model} {year}: O puro prazer de dirigir. Motor de altíssimo rendimento, tração inteligente e cockpit focado na pilotagem esportiva com tecnologia de última geração.",
        "Audi": f"{brand} {model} {year}: Vanguarda da tecnologia automotiva. A lendária tração integral Quattro combinada a design arrojado e acabamento premium incomparável.",
        "Mercedes-Benz": f"{brand} {model} {year}: O ápice do luxo e esportividade. Engenharia impecável, presença imponente e sofisticação artesanal em cada detalhe.",
        "Ferrari": f"{brand} {model} {year}: Pura paixão italiana e DNA de competição. Aceleração brutal, aerodinâmica esculpida pelo vento e uma melodia sonora emocionante.",
        "Toyota": f"{brand} {model} {year}: Engenharia esportiva pura com calibração de pista. Dinâmica impecável, tração traseira responsiva e alta durabilidade comprovada.",
        "Ford": f"{brand} {model} {year}: A lenda do muscle car com potência e fúria sonora incomparáveis. Desempenho emocionante e tradição nas pistas.",
        "Volvo": f"{brand} {model} {year}: Máxima segurança escandinava aliada a propulsão híbrida sustentável, acabamento minimalista de luxo e tecnologia autônoma avançada."
    }
    
    brand_str = str(brand)
    return fallbacks.get(
        brand_str,
        f"{brand} {model} {year}: Veículo de procedência revisado, combinando potência, conforto e tecnologias avançadas de segurança e conectividade para uma experiência de condução superior."
    )
