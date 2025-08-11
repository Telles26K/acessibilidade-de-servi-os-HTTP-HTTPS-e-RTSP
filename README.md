# Teste de Conexão para HTTP, HTTPS e RTSP

Este programa testa se um endereço IP responde nas portas padrão dos serviços:

- **HTTP:** 80 e 8080
- **HTTPS:** 443
- **RTSP:** 554

Ele verifica se cada porta está acessível, se responde ou se está inacessível, mostrando o resultado diretamente no terminal.

> **Aviso:** Este script foi desenvolvido **exclusivamente para fins educacionais e de conscientização em segurança digital**.  
> Criado por um entusiasta de segurança digital, com o objetivo de mostrar de forma simples como verificar a acessibilidade de serviços em rede e promover boas práticas de segurança.

## Funcionalidades

- Teste de conexão HTTP (80 e 8080)
- Teste de conexão HTTPS (443)
- Teste de conexão RTSP (554)
- Retorno no terminal informando:
  - Porta acessível
  - Código de resposta
  - Porta inacessível

## Requisitos

- Python 3.7 ou superior
- Bibliotecas: `requests` e `socket`

### Instalação das dependências

```bash
pip install requests
```

## Como usar

1. Edite o arquivo `acessibilidade de serviços HTTP, HTTPS e RTSP.py` e substitua o IP desejado na lista `ips`.
2. Execute o script:

```bash
python "acessibilidade de serviços HTTP, HTTPS e RTSP.py"
```

Os resultados serão exibidos diretamente no terminal.
