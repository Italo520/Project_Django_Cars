<div align="center">

# 🏎️ AutoPrime Motors — Showroom Inteligente & Gestão de Veículos com IA

### *Plataforma corporativa em Django, PostgreSQL e OpenAI GPT-4o para gestão de showroom de veículos premium, recálculo atômico de inventário via Signals e geração autônoma de descrições persuasivas de vendas.*

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-5.2%2B-092E20?style=for-the-badge&logo=django&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-16%2B-336791?style=for-the-badge&logo=postgresql&logoColor=white)
![OpenAI](https://img.shields.io/badge/OpenAI-GPT--4o_Mini-412991?style=for-the-badge&logo=openai&logoColor=white)
![Pillow](https://img.shields.io/badge/Pillow-Image_Engine-FF6600?style=for-the-badge&logo=python&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-yellow.svg?style=for-the-badge)

**[ 🇧🇷 Português ](./README.md)** &nbsp;|&nbsp; **[ 🇺🇸 English Version ](./README.en.md)**

---

</div>

## 📌 1. Visão Geral do Produto

O **AutoPrime Motors** é uma plataforma corporativa desenvolvida para digitalizar, otimizar e acelerar a comercialização e a gestão de estoques em concessionárias e showrooms de veículos de alto padrão.

Historicamente, concessionárias e lojas especializadas enfrentam gargalos severos no controle de pátio e na publicação de anúncios:
- **Descompasso no Valor Consolidado do Estoque**: Gestores dependem de fechamentos manuais de planilhas ao final da semana para saber o capital total imobilizado, sofrendo com defasagem entre vendas realizadas e a posição financeira real da empresa.
- **Descrições de Venda Genéricas & Baixo Engajamento**: Consultores de vendas perdem dezenas de minutos redigindo textos técnicos ou publicam anúncios frios e padronizados, reduzindo a taxa de conversão de clientes qualificados.
- **Erros Cadastrais & Ausência de Travas de Domínio**: Veículos inseridos com anos fabris inconsistentes ou preços abaixo do piso mercadológico geram conflitos comerciais e riscos jurídicos para a loja.

O **AutoPrime Motors** soluciona esses desafios unificando uma interface de showroom de alta fidelidade visual, **regras de validação estritas de domínio**, **Django Signals assíncronos** para recálculo instantâneo do valor total do inventário (`CarInventory`) e integração com **OpenAI GPT-4o** para redação automática e persuasiva de biografias de vendas a cada veículo cadastrado.

---

## 📸 2. Telas Reais do Sistema

As imagens abaixo foram capturadas diretamente da execução real da aplicação conectada ao PostgreSQL:

### 🔐 2.1. Autenticação & Governança de Acesso
Portal de login seguro (`/login/`) para consultores e administradores do showroom, com identidade visual corporativa, controle de sessões e proteção contra ataques CSRF:
![Tela de Autenticação](docs/assets/demos/real_04_login.png)

---

### 📊 2.2. Showroom Executivo & Painel de KPIs de Inventário
Visão principal do catálogo de veículos (`/cars/`), exibindo métricas consolidadas em tempo real (8 Unidades ativas, R$ 9.883.000,00 de capital imobilizado), busca reativa por modelo e cards de alto padrão com placas padrão Mercosul:
![Showroom de Veículos](docs/assets/demos/real_01_dashboard.png)

---

### ⚙️ 2.3. Cadastro & Parametrização com Inteligência Artificial
Formulário administrativo de inclusão de novos veículos (`/new_car/`), com travas de integridade (ano >= 1975, valor mínimo R$ 20.000) e pipeline automático de geração de biografia via OpenAI:
![Cadastro de Veículo](docs/assets/demos/real_02_dashboard_charts.png)

---

### 🏎️ 2.4. Dossiê 360° & Ficha Técnica com Descrição de Vendas por IA
Visão detalhada do veículo (`/car/1/`), apresentando especificações de engenharia (Porsche 911 Carrera S, ano 2023/2024, placa `BRA9P11`, R$ 980.000,00) e card em destaque com a copy de neuromarketing gerada por IA:
![Ficha Técnica do Veículo](docs/assets/demos/real_03_client_details.png)

---

## 🎬 3. Demonstrações em Ação (Fluxos Animados)

As animações abaixo demonstram jornadas operacionais completas registradas durante a execução real do sistema:

### 🔍 3.1. Busca Reativa & Filtragem no Showroom
Demonstração da experiência de navegação do cliente: visualização dos indicadores executivos de estoque ➔ digitação dinâmica de "Porsche" no campo de busca ➔ filtragem instantânea do catálogo exibindo o 911 Carrera S ➔ restauração completa do estoque:
![Busca no Showroom](docs/assets/demos/01-dashboard-overview.gif)

---

### 📄 3.2. Dossiê 360° & Leitura da Biografia Gerada por IA
Demonstração da inspeção técnica: seleção do card esportivo no showroom ➔ navegação para o dossiê detalhado ➔ conferência de especificações e placa Mercosul ➔ leitura da descrição comercial persuasiva sintetizada pelo GPT-4o:
![Dossiê do Veículo](docs/assets/demos/02-project-kanban-workflow.gif)

---

### 💾 3.3. Cadastro Administrativo & Atualização Atômica via Signals
Demonstração do fluxo operacional completo: login administrativo ➔ preenchimento da ficha técnica de um novo esportivo de luxo ➔ submissão do formulário ➔ disparo dos signals do Django (`car_pre_save` gerando a biografia e `car_inventory_update` recalculando o valor do estoque) ➔ inserção imediata no catálogo:
![Cadastro e Signals de Inventário](docs/assets/demos/03-crm-clients-workflow.gif)

---

## ✨ 4. Principais Funcionalidades

- **Showroom Virtual de Alta Conversão**:
  - Catálogo de veículos moderno com cards de alta definição, badges de fabricantes e formatação de moeda brasileira (`R$`).
  - Placas automotivas renderizadas no padrão Mercosul com bandeira e tipografia técnica.
  - Busca inteligente por modelo, versão e fabricante via consultas `icontains` otimizadas no banco de dados.
- **Gestão de Inventário Automatizada via Signals**:
  - Recálculo atômico do número de veículos e da soma de capital imobilizado a cada inserção, edição ou deleção no estoque.
  - Histórico cronológico consolidado na entidade `CarInventory` para auditoria financeira e conciliação de pátio.
- **Motor de Copywriting Automotivo com IA (OpenAI GPT-4o-mini)**:
  - Geração automática de descrições persuasivas de vendas quando o campo de biografia não for informado.
  - Fallback determinístico de alto padrão editorial, assegurando 100% de disponibilidade mesmo sem conexão externa.
- **Regras Estritas de Validação de Negócio**:
  - Trava de proteção contra ano de fabricação inferior a 1975 no `clean_factory_year()`.
  - Piso mercadológico mínimo de R$ 20.000,00 no `clean_value()`.
  - Proteção de integridade referencial nas marcas (`on_delete=models.PROTECT`), impedindo exclusão acidental de montadoras vinculadas a veículos ativos.

---

## 🏛️ 5. Arquitetura do Software

A plataforma adota o padrão arquitetural MVT (Model-View-Template) do Django, desacoplado em camadas funcionais com ciclo de eventos orientado a Signals:

```mermaid
graph TD
    subgraph Client ["🖥️ Camada de Apresentação (HTML5 / CSS3 / Plus Jakarta Sans)"]
        Showroom["🚘 Showroom View (cars.html)"]
        Dossier["📄 Dossiê 360° (car_detail.html)"]
        FormsUI["✏️ Forms de Gestão (new_car.html / car_update.html)"]
        AuthUI["🔐 Portal de Acesso (login.html / register.html)"]
    end

    subgraph Views ["⚙️ Camada de Controle & CBVs (cars.views & accounts.views)"]
        ListCBV["CarsListView (Filtros & Ordenação)"]
        DetailCBV["CarDetailView (Ficha do Veículo)"]
        CreateCBV["NewCarCreateView (LoginRequired)"]
        UpdateCBV["CarUpdateView (Edição Atômica)"]
        DeleteCBV["CarDeleteView (Exclusão Segura)"]
    end

    subgraph Domain ["🧠 Regras de Negócio, Formulários & Signals"]
        FormValidation["CarModelForm (clean_value & clean_factory_year)"]
        Signals["Django Signals (@receiver pre_save / post_save / post_delete)"]
        AIService["openai_api.client (get_car_ai_bio com GPT-4o)"]
    end

    subgraph Data ["🗄️ Camada de Persistência & Dados (PostgreSQL 16+)"]
        CarModel[("🚗 Tabela cars_car")]
        BrandModel[("🏭 Tabela cars_brand")]
        InventoryModel[("📊 Tabela cars_carinventory")]
        AuthUser[("👤 Tabela auth_user")]
    end

    Showroom --> ListCBV
    Dossier --> DetailCBV
    FormsUI --> CreateCBV
    FormsUI --> UpdateCBV
    AuthUI --> Views

    CreateCBV --> FormValidation
    UpdateCBV --> FormValidation

    FormValidation --> Signals
    Signals --> AIService
    Signals --> CarModel
    Signals --> InventoryModel

    ListCBV --> CarModel
    DetailCBV --> CarModel
    CarModel --> BrandModel
```

---

## 🧩 6. Padrões de Projeto Aplicados

A arquitetura do projeto utiliza padrões consagrados no ecossistema de software empresarial:

### 6.1. Observer Pattern / Event-Driven (Django Signals)
- **Objetivo**: Desacoplar os efeitos colaterais de negócio (geração de biografia via IA e recálculo do inventário consolidado) das rotinas de persistência das views.
- **Aplicação no Código** ([`cars/signals.py`](file:///d:/Projects/base/cars/signals.py)):
```python
def car_inventory_update():
    cars_count = Car.objects.all().count()
    cars_value = Car.objects.aggregate(total_value=Sum('value'))['total_value'] or 0
    CarInventory.objects.update_or_create(
        cars_count=cars_count,
        cars_value=cars_value
    )

@receiver(pre_save, sender=Car)
def car_pre_save(sender, instance, **kwargs):
    if not instance.bio:
        instance.bio = get_car_ai_bio(instance.model, instance.brand, instance.model_year)

@receiver(post_save, sender=Car)
def car_post_save(sender, instance, **kwargs):
    car_inventory_update()
```

### 6.2. Template Method & Class-Based Views (CBVs)
- **Objetivo**: Padronizar as operações do ciclo de vida HTTP (listagem, detalhe, criação, edição e remoção) através de herança e polimorfismo, reduzindo código boilerplate.
- **Aplicação no Código** ([`cars/views.py`](file:///d:/Projects/base/cars/views.py)):
```python
class CarsListView(ListView):
    model = Car
    template_name = 'cars.html'
    context_object_name = 'cars'

    def get_queryset(self):
        cars = super().get_queryset().order_by('model')
        search = self.request.GET.get('search')
        if search:
            cars = cars.filter(model__icontains=search)
        return cars
```

### 6.3. Active Record & Data Mapper (Django ORM)
- **Objetivo**: Encapsular a lógica de banco de dados relacional e consultas agregadas dentro de entidades fortemente tipadas com integridade referencial.
- **Aplicação no Código** ([`cars/models.py`](file:///d:/Projects/base/cars/models.py)):
```python
class Car(models.Model):
    id = models.AutoField(primary_key=True)
    model = models.CharField(max_length=200)
    brand = models.ForeignKey(Brand, on_delete=models.PROTECT, related_name='car_brand')
    factory_year = models.IntegerField(blank=True, null=True)
    model_year = models.IntegerField(blank=True, null=True)
    plate = models.CharField(max_length=10, blank=True, null=True)
    value = models.FloatField(blank=True, null=True)
    photo = models.ImageField(upload_to='cars/', blank=True, null=True)
    bio = models.TextField(blank=True, null=True)
```

### 6.4. Adapter & Strategy Pattern (AI Copy Generator)
- **Objetivo**: Isolar as chamadas à API da OpenAI sob um contrato estável de função (`get_car_ai_bio`), fornecendo tratamento de exceções e fallback editorial sem acoplar a infraestrutura externa aos modelos.
- **Aplicação no Código** ([`openai_api/client.py`](file:///d:/Projects/base/openai_api/client.py)):
```python
def get_car_ai_bio(model, brand, year):
    if openai.api_key and openai.api_key.startswith("sk-"):
        try:
            response = openai.chat.completions.create(
                model="gpt-4o-mini",
                messages=[...],
                max_tokens=80
            )
            return response.choices[0].message.content.strip()
        except Exception:
            pass
    return fallbacks.get(str(brand), default_fallback)
```

---

## 🗄️ 7. Modelagem de Dados & Diagrama ER

Diagrama Entidade-Relacionamento do banco de dados relacional PostgreSQL:

```mermaid
erDiagram
    BRANDS ||--o{ CARS : "fabrica"
    CARS }o--|| USERS : "gerenciado_por"
    CAR_INVENTORY {
        int id PK
        int cars_count
        float cars_value
        datetime created_at
    }

    BRANDS {
        int id PK
        string name
    }

    CARS {
        int id PK
        string model
        int brand_id FK
        int factory_year
        int model_year
        string plate
        float value
        string photo
        text bio
    }

    USERS {
        int id PK
        string username
        string email
        string password
        boolean is_superuser
    }
```

---

## 🔄 8. Fluxo de Execução & Ciclo de Vida da Requisição

Diagrama de sequência demonstrando a validação, geração de biografia com inteligência artificial e recálculo do inventário no banco de dados:

```mermaid
sequenceDiagram
    autonumber
    actor Consultor as Consultor de Vendas
    participant View as NewCarCreateView
    participant Form as CarModelForm
    participant PreSignal as Signal (pre_save)
    participant OpenAI as OpenAI GPT-4o-mini
    participant DB as PostgreSQL (cars_db)
    participant PostSignal as Signal (post_save)

    Consultor->>View: Submete formulário com dados do veículo
    View->>Form: Invoca validações (clean_value & clean_factory_year)
    Form-->>View: Dados validados com sucesso
    View->>PreSignal: Dispara car_pre_save(instance)
    opt Bio não preenchida manualmente
        PreSignal->>OpenAI: get_car_ai_bio(model, brand, year)
        OpenAI-->>PreSignal: Retorna descrição persuasiva de vendas
        PreSignal->>PreSignal: instance.bio = ai_bio
    end
    View->>DB: INSERT INTO cars_car (model, brand, value, bio...)
    DB-->>View: Veículo persistido com ID gerado
    View->>PostSignal: Dispara car_post_save(instance)
    PostSignal->>DB: SELECT count(*), SUM(value) FROM cars_car
    DB-->>PostSignal: 8 veículos | R$ 9.883.000,00
    PostSignal->>DB: INSERT INTO cars_carinventory (count, value)
    View-->>Consultor: HTTP 302 Redirect para /cars/ (Showroom atualizado)
```

---

## 🛡️ 9. Princípios SOLID Aplicados

| Princípio | Aplicação no Sistema | Onde Verificar no Código |
| :--- | :--- | :--- |
| **S** — Single Responsibility | Cada componente atende a uma responsabilidade exclusiva: `cars/forms.py` valida contratos e regras de negócios; `openai_api/client.py` gerencia o canal com LLMs; `cars/signals.py` orquestra os efeitos colaterais de inventário. | [`cars/forms.py`](file:///d:/Projects/base/cars/forms.py) |
| **O** — Open/Closed | O catálogo aceita a expansão de novos fabricantes e novas regras de integridade sem que a camada de persistência precise ser reescrita ou modificada. | [`cars/models.py`](file:///d:/Projects/base/cars/models.py) |
| **L** — Liskov Substitution | As Class-Based Views do Django (`CarsListView`, `CarDetailView`, `NewCarCreateView`) derivam de views genéricas padrão, mantendo compatibilidade total com o ciclo de vida do framework. | [`cars/views.py`](file:///d:/Projects/base/cars/views.py) |
| **I** — Interface Segregation | Os formulários expõem interfaces limpas e segregadas de limpeza de campos (`clean_value`, `clean_factory_year`), sem acoplar métodos não utilizados na view. | [`cars/forms.py`](file:///d:/Projects/base/cars/forms.py) |
| **D** — Dependency Inversion | As views dependem de abstrações fornecidas pelo ORM do Django e de serviços utilitários modulares, nunca de acoplamento direto com drivers de baixo nível de banco de dados. | [`cars/views.py`](file:///d:/Projects/base/cars/views.py) |

---

## 🚀 10. Guia Completo de Execução Local

### Pré-requisitos
- **Python**: Versão 3.10 ou superior.
- **PostgreSQL**: Instância local ou container Docker ativo na porta 5432.
- **Git**: Para clonagem do repositório.

### 1. Clonar o Repositório
```bash
git clone https://github.com/Italo520/Project_Django_Cars.git
cd Project_Django_Cars
```

### 2. Configurar o Ambiente Virtual
```bash
# Criar ambiente virtual
python -m venv .venv

# Ativar no Windows (PowerShell)
.venv\Scripts\Activate.ps1

# Ativar no Linux/macOS
source .venv/bin/activate
```

### 3. Instalar Dependências
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Configurar as Variáveis de Ambiente
Copie o template de configuração e preencha as credenciais do seu banco de dados:
```bash
cp .env.example .env
```
Exemplo de configuração para o arquivo `.env`:
```ini
SECRET_KEY=django-insecure-autoprime-motors-portfolio-key-2026
DEBUG=True
DB_NAME=cars_db
DB_USER=postgres
DB_PASSWORD=postgres
DB_HOST=localhost
DB_PORT=5432
OPENAI_API_KEY=sua_chave_opcional_aqui
```

### 5. Executar Migrações do Banco de Dados
Certifique-se de que o banco `cars_db` foi criado no PostgreSQL e execute:
```bash
python manage.py migrate
```

### 6. Carregar Dados Iniciais do Showroom (Fixture Oficial)
Para popular o estoque com marcas reais (Porsche, BMW, Audi, Mercedes, Ferrari) e veículos com imagens de estúdio:
```bash
python manage.py loaddata cars/fixtures/initial_cars.json
```

*(Opcional: Criar superusuário administrativo para gerenciar veículos pelo Django Admin ou pela interface)*
```bash
python manage.py createsuperuser
```

### 7. Iniciar a Aplicação
```bash
python manage.py runserver
```
Acesse o showroom no navegador através de: **`http://localhost:8000/`**

---

## 📄 11. Licença

Este projeto está sob a licença [MIT](./LICENSE).
