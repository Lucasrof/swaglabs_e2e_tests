```markdown

# SwagLabs E2E Tests

End-to-end (E2E) test automation project for Swag Labs, focused on QA validations of login functionality.

## Objective
Automate validation of Swag Labs login flows to ensure functionality behaves as expected.

## Technologies
- **Language**: Python 3.8+
- **Test Framework**: Pytest, Playwright
- **Package Manager**: pip
- **Version Control**: Git/GitLab

```

### Estrutura do Projeto:

| Pasta/Arquivo          | Descrição                          |
|------------------------|------------------------------------|
| `config/`              | Arquivos de configuração do projeto|
| `pages/`               | Page Objects do Playwright         |
| `reports/html/`        | Relatórios HTML gerados           |
| `tests/`               | Casos de teste automatizados       |
| `utils/`               | Utilitários e helpers             |
| `requirements.txt`     | Dependências do projeto           |

```
## Prerequisites
- Python 3.8+
- Git
- Modern browser (Chrome, Firefox, Edge)

## Setup
1. Clone repository:
   ```bash
   git clone https://gitlab.com/lucasrof7/swaglabs_e2e_tests.git
   cd swaglabs_e2e_tests
   

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
 

3. Configure environment (optional):
   ```bash
   cp .env.example .env
   # Edit .env with your test credentials
   ```

## Test Cases
### 1. Successful Login
**File**: `tests/test_login.py`  

**Scenario**:
- Access login page
- Enter valid credentials (standard_user/secret_sauce)
- Verify products page loads

### 2. Failed Login
**File**: `tests/test_login02.py`  

**Scenario**:
- Access login page
- Enter invalid credentials
- Verify error message appears

## Execution
Run all tests:
```bash
python -m pytest
```

Run specific test:
```bash
python -m pytest tests/(name_test).py
```

Generate HTML report (after execution):
```bash
open reports/html/report.html
```

For interactive debugging:
```bash
playwright codegen https://www.saucedemo.com/
```

## Reports
Test results are automatically generated in:
- HTML format: `reports/html/report.html`
- Console output with detailed logs

## Contributing
1. Create feature branch:
   ```bash
   git checkout -b feature/new-test
   ```

2. Commit changes:
   ```bash
   git commit -m "Add new login validation"
   ```

3. Push to GitLab:
   ```bash
   git push origin feature/new-test
   ```

## Contact
For questions or suggestions, please contact:
- **QA Engineer**: Lucas Rosa
- **Email**: lucasrof7@gmail.com

