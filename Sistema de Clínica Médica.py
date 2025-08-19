from datetime import datetime

# -------------------------------
# Superclasse Pessoa
# -------------------------------
class Pessoa:
    def __init__(self, nome: str, cpf: str, data_nascimento: str):
        self.nome = nome
        self.cpf = cpf
        self.data_nascimento = data_nascimento

    def exibir_dados(self):
        return f"Nome: {self.nome}, CPF: {self.cpf}, Nascimento: {self.data_nascimento}"


# -------------------------------
# Classe Paciente
# -------------------------------
class Paciente(Pessoa):
    def __init__(self, nome: str, cpf: str, data_nascimento: str):
        super().__init__(nome, cpf, data_nascimento)
        self.historico_medico = []
        self.consultas = []

    def adicionar_historico(self, info: str):
        self.historico_medico.append(info)

    def agendar_consulta(self, consulta):
        self.consultas.append(consulta)

    def listar_consultas(self):
        return [f"{c.data_hora} - {c.medico.nome} ({c.status})" for c in self.consultas]


# -------------------------------
# Classe Medico
# -------------------------------
class Medico(Pessoa):
    def __init__(self, nome: str, cpf: str, data_nascimento: str, especialidade: str, crm: str):
        super().__init__(nome, cpf, data_nascimento)
        self.especialidade = especialidade
        self.crm = crm
        self.agenda = []

    def ver_agenda(self):
        return [f"{c.data_hora} - Paciente: {c.paciente.nome} ({c.status})" for c in self.agenda]

    def atender_consulta(self, consulta, observacao: str):
        if consulta in self.agenda and consulta.status == "Agendada":
            consulta.concluir(observacao)
            consulta.paciente.adicionar_historico(f"Consulta em {consulta.data_hora}: {observacao}")


# -------------------------------
# Classe Consulta
# -------------------------------
class Consulta:
    def __init__(self, data_hora: datetime, paciente: Paciente, medico: Medico):
        self.data_hora = data_hora
        self.paciente = paciente
        self.medico = medico
        self.status = "Agendada"
        self.observacoes = ""

    def marcar(self):
        self.status = "Agendada"

    def concluir(self, obs: str):
        self.status = "Concluída"
        self.observacoes = obs

    def cancelar(self):
        self.status = "Cancelada"


# -------------------------------
# Classe Clinica
# -------------------------------
class Clinica:
    def __init__(self):
        self.pacientes = []
        self.medicos = []
        self.consultas = []

    def adicionar_paciente(self, paciente: Paciente):
        self.pacientes.append(paciente)

    def adicionar_medico(self, medico: Medico):
        self.medicos.append(medico)

    def agendar_consulta(self, paciente: Paciente, medico: Medico, data_hora: datetime):
        consulta = Consulta(data_hora, paciente, medico)
        self.consultas.append(consulta)
        paciente.agendar_consulta(consulta)
        medico.agenda.append(consulta)
        return consulta

    def listar_consultas_por_medico(self, medico: Medico):
        return medico.ver_agenda()

    def listar_consultas_por_paciente(self, paciente: Paciente):
        return paciente.listar_consultas()


# Criar clínica
clinica = Clinica()

# Criar médico e paciente
med1 = Medico("Dra. Alice", "11122233344", "1980-05-10", "Cardiologia", "CRM1234")
pac1 = Paciente("Pedro Lucas", "55566677788", "1990-02-20")

# Adicionar na clínica
clinica.adicionar_medico(med1)
clinica.adicionar_paciente(pac1)

# Agendar consulta
consulta1 = clinica.agendar_consulta(pac1, med1, datetime(2025, 8, 25, 14, 0))

# Médico atender consulta
med1.atender_consulta(consulta1, "Paciente com pressão alta. Prescrito medicamento.")

# Listar consultas
print(clinica.listar_consultas_por_paciente(pac1))
print(clinica.listar_consultas_por_medico(med1))
print(pac1.historico_medico)
