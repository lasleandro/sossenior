# 📋 Survey Question Mapping Guide

## Overview
The exported CSV and Excel files now include question number prefixes (Q1_, Q2_, etc.) to make data analysis easier. This document maps each column to its corresponding question in the survey form.

## Column Mapping

### **System Fields**
- `ID` - Unique submission identifier
- `Session_ID` - Browser session identifier for partial saves
- `Complete` - Whether submission is complete (Sim/Não)
- `Current_Step` - Last completed step in multi-step form
- `Created_At` - Timestamp when submission was created
- `Updated_At` - Timestamp when submission was last updated

### **Q1-Q3: Demographics**
- `Q1_Respondent_Type` - **"Quem está respondendo esta pesquisa?"**
  - Values: idoso, familiar, cuidador, amigo_vizinho, profissional_saude, outros
  
- `Q2_Age_Range` - **"Qual a faixa etária da pessoa idosa?"**
  - Values: 60-65, 66-70, 71-75, 76-80, 81-85, acima-85
  
- `Q3_Income_Range` - **"Qual a faixa de renda familiar mensal?"**
  - Values: ate-2000, 2001-4000, 4001-6000, 6001-10000, acima-10000

### **Q4: Task Difficulties**
- `Q4_Difficult_Tasks` - **"Quais tarefas são mais difíceis de realizar?"** (múltipla escolha)
  - Values: pagamento_contas, emprestimos_cartao, gov_inss, documentos_cartorio, viagens_compras, digitais_tecnologia
  
- `Q4_Other_Task` - **"Outras dificuldades"** (texto livre)

### **Q5: Priority Rankings**
- `Q5_Priority_Emprestimos` - **Prioridade: Empréstimos/Cartão** (1-7)
- `Q5_Priority_Gov_INSS` - **Prioridade: Governo/INSS** (1-7)
- `Q5_Priority_Documentos` - **Prioridade: Documentos/Cartório** (1-7)
- `Q5_Priority_Viagens` - **Prioridade: Viagens/Compras** (1-7)
- `Q5_Priority_Digitais` - **Prioridade: Serviços Digitais** (1-7)
- `Q5_Priority_Pagamentos` - **Prioridade: Pagamentos** (1-7)
- `Q5_Priority_Outros` - **Prioridade: Outros** (1-7)
- `Q5_Priority_Outros_Desc` - **Descrição de "Outros"** (texto livre)

### **Q6: Service Interest**
- `Q6_Would_Use_Service` - **"Você utilizaria um serviço como esse?"**
  - Values: sim, talvez, nao

### **Q7: Service Priorities**
- `Q7_Service_Priority_Atendimento` - **Prioridade: Atendimento Personalizado** (1-7)
- `Q7_Service_Priority_Seguranca` - **Prioridade: Segurança** (1-7)
- `Q7_Service_Priority_Espaco` - **Prioridade: Espaço Físico** (1-7)
- `Q7_Service_Priority_Relatorio` - **Prioridade: Relatórios** (1-7)
- `Q7_Service_Priority_Online` - **Prioridade: Atendimento Online** (1-7)
- `Q7_Service_Priority_Presencial` - **Prioridade: Atendimento Presencial** (1-7)
- `Q7_Service_Priority_Outros` - **Prioridade: Outros** (1-7)
- `Q7_Service_Priority_Outros_Desc` - **Descrição de "Outros"** (texto livre)

### **Q8-Q11: Access Preferences**
- `Q8_Preferred_Access` - **"Como prefere ser atendido?"**
  - Values: presencial, online, indiferente
  
- `Q9_Travel_Time` - **"Tempo de deslocamento aceitável"**
  - Values: ate-15min, ate-30min, ate-1h, mais-1h
  
- `Q10_Session_Duration` - **"Duração ideal do atendimento"**
  - Values: ate-30min, 30min-1h, 1h-1h30, mais-1h30
  
- `Q11_Online_Experience` - **"Experiência com serviços online"**
  - Values: sim-frequentemente, sim-as-vezes, nao

### **Q12-Q14: Pricing**
- `Q12_Single_Service_Price` - **"Preço para serviço avulso"**
  - Values: ate-100, 101-130, 131-160, 161-200, acima-200
  
- `Q13_Monthly_Plan_Interest` - **"Interesse em plano mensal"**
  - Values: sim, talvez, nao
  
- `Q14A_Package1_Price` - **"Preço Pacote 1 (Básico)"**
  - Values: ate-200, 201-240, 241-300, acima-300
  
- `Q14B_Package2_Price` - **"Preço Pacote 2 (Intermediário)"**
  - Values: ate-300, 301-400, 401-500, acima-500
  
- `Q14C_Package3_Price` - **"Preço Pacote 3 (Completo)"**
  - Values: ate-450, 451-540, 541-650, acima-650

### **Q15 & Contact: Final Information**
- `Q15_Additional_Suggestions` - **"Sugestões adicionais"** (texto livre)
- `Contact_Email` - **"Email para contato"**
- `Contact_WhatsApp` - **"WhatsApp para contato"**
- `Contact_Notification_Preference` - **"Preferência de notificação"**
  - Values: email, whatsapp, ambos

## Data Analysis Tips

### **Quick Analysis Queries**

1. **Demographics Breakdown:**
   ```sql
   SELECT Q1_Respondent_Type, COUNT(*) 
   FROM survey_data 
   GROUP BY Q1_Respondent_Type
   ```

2. **Service Interest by Age:**
   ```sql
   SELECT Q2_Age_Range, Q6_Would_Use_Service, COUNT(*)
   FROM survey_data 
   GROUP BY Q2_Age_Range, Q6_Would_Use_Service
   ```

3. **Most Difficult Tasks:**
   ```sql
   SELECT Q4_Difficult_Tasks, COUNT(*)
   FROM survey_data 
   WHERE Q4_Difficult_Tasks != ''
   GROUP BY Q4_Difficult_Tasks
   ```

### **Excel Pivot Table Suggestions**

1. **Rows:** Q1_Respondent_Type
   **Columns:** Q6_Would_Use_Service
   **Values:** Count of ID

2. **Rows:** Q2_Age_Range
   **Columns:** Q8_Preferred_Access
   **Values:** Count of ID

3. **Rows:** Q3_Income_Range
   **Columns:** Q12_Single_Service_Price
   **Values:** Count of ID

### **Priority Analysis**

The Q5_ and Q7_ priority fields use rankings from 1-7:
- **1** = Highest Priority
- **7** = Lowest Priority
- **Empty** = Not ranked

To find average priority:
```sql
SELECT AVG(CAST(Q5_Priority_Emprestimos AS FLOAT))
FROM survey_data 
WHERE Q5_Priority_Emprestimos != ''
```

## File Format Details

### **CSV Export**
- Encoding: UTF-8
- Separator: Comma (,)
- Text qualifier: Double quotes (")
- Filename: `sos_senior_survey_data_YYYYMMDD_HHMMSS.csv`

### **Excel Export**
- Format: .xlsx (Excel 2010+)
- Sheet name: "Survey_Data"
- Auto-adjusted column widths
- Filename: `sos_senior_survey_data_YYYYMMDD_HHMMSS.xlsx`

---

## 🔍 Quick Reference Card

| Prefix | Category | Questions |
|--------|----------|-----------|
| Q1-Q3  | Demographics | Respondent, Age, Income |
| Q4     | Task Difficulties | Multiple choice + other |
| Q5     | Task Priorities | Rankings 1-7 |
| Q6     | Service Interest | Yes/Maybe/No |
| Q7     | Service Priorities | Rankings 1-7 |
| Q8-Q11 | Access Preferences | How, when, where |
| Q12-Q14| Pricing | Service prices |
| Q15    | Final Feedback | Suggestions |
| Contact| Contact Info | Email, WhatsApp, preference |

**This mapping makes survey data analysis much easier!** 📊
