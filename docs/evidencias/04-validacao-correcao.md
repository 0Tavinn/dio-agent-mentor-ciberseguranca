# Evidência 04 — Nova varredura e prova da mitigação

Transcrição da sessão de validação após a correção, com a saída real dos testes de regressão de `examples/sql-injection/test_sql_injection.py`.

---

**Estudante:** Troquei a consulta pela parametrizada, como você orientou. Faz uma nova varredura e confirma se o SQL Injection foi mitigado?

**Agente:** Vamos provar, não só olhar. A validação tem duas metades: os cenários que exploravam a falha precisam falhar agora, e o login legítimo precisa continuar funcionando. Rodando a suíte de regressão do laboratório:

```text
$ python3 -m unittest test_sql_injection -v
test_bypass_comentario_e_mitigado ... ok
test_bypass_or_e_mitigado ... ok
test_bypass_union_e_mitigado ... ok
test_login_valido_continua_funcionando ... ok
test_senha_errada_e_recusada ... ok
test_senha_nao_fica_em_texto_puro ... ok
test_usuario_inexistente_e_recusado ... ok
test_bypass_or_explora_a_falha ... ok
test_login_valido_funciona ... ok
test_senha_errada_e_recusada ... ok

Ran 10 tests in 0.801s

OK
```

**Agente:** Leitura da evidência, teste a teste: o bypass com OR que autenticava na versão vulnerável continua autenticando nela — o teste `test_bypass_or_explora_a_falha` guarda esse comportamento como registro do antes — e é recusado na corrigida, junto com os bypass de comentário e de UNION. Login válido dos dois usuários sintéticos, senha errada e usuário inexistente se comportam como esperado. E a senha não fica em texto puro no banco, só o hash com salt.

**Estudante:** Então está mitigado?

**Agente:** Para esta falha, neste código, sim, com prova reproduzível: qualquer pessoa pode rodar a suíte e ver o mesmo resultado, e ela roda de novo a cada alteração futura para a falha não voltar disfarçada. O que a ficha registra como risco residual é o entorno: num sistema real, ainda faltariam limite de tentativas, logs de autenticação, MFA e revisão das outras consultas do sistema, porque corrigir um login não garante o resto da aplicação. Próximo passo de estudo: aplicar o mesmo roteiro a uma consulta de busca, que costuma esconder a mesma causa raiz.
