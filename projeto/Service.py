
from models.Servico import Servico
from datetime import datetime, date
from dao_sql.servicodao import ServicoDAO
from models.cliente import Cliente
from dao_sql.clientedao import ClienteDAO
from models.Profissional import Profissional
from dao_sql.profissionaldao import ProfissionalDAO
from models.horario import Horario
from dao_sql.horariodao import horarioDAO
from models.Atendimento import Atendimento
from dao_sql.atendimentodao import AtendimentoDAO
from models.Convenio import Convenio
from dao_sql.conveniodao import ConvenioDAO
from models.AtendimentoItens import AtendimentoItens
from dao_json.AtendimentoItensDAO import AtendimentoItensDAO
from datetime import datetime, timedelta
from pathlib import Path
class Service:
    PASTA_FOTOS = Path("imagens/perfis")
    SEM_FOTO = "imagens/semfoto.png"
# SERVIÇOS
    @staticmethod
    def servico_inserir(descricao, valor):
        for obj in Service.servico_listar():
            if obj.get_descricao() == descricao:
                raise ValueError("Serviço já cadastrado")
        c = Servico(0, descricao, valor)
        ServicoDAO().inserir(c)
    @staticmethod
    def servico_listar():
        r=ServicoDAO().listar()
        r.sort(key = lambda obj : obj.get_descricao())
        return r
    @staticmethod
    def servico_listar_id(id):
        return ServicoDAO().listar_id(id)
    @staticmethod
    def servico_listar_descricao(descricao):
        return ServicoDAO().listar_descricao(descricao)
    @staticmethod
    def servico_atualizar(id, descricao, valor):
        for obj in Service.servico_listar():
            if obj.get_id() != id and obj.get_descricao() == descricao:
                raise ValueError("Descrição já cadastrada em outro serviço.")
        c = Servico(id, descricao, valor)
        ServicoDAO().atualizar(c)
    @staticmethod
    def servico_excluir(id):
        for obj in Service.horario_listar():
            if obj.get_id_servico() == id:
                raise ValueError("Serviço já agendado: não é possível excluir")
        # c = Servico(id, "sem descrição", 0)
        ServicoDAO().excluir(id)
# CLIENTES
    @staticmethod
    def cliente_inserir(nome, email, senha, fone, id_convenio, adm= False, foto=None):
        if adm == False and email == "admin": raise ValueError("E-mail reservado para o administrador.")
        for obj in Service.cliente_listar():
            if obj.get_email() == email:
                raise ValueError("E-mail já ultilizado")
        for i in Service.profissional_listar():
                if i.get_id() != id and i.get_email() == email:
                    raise ValueError("E-mail já ultilizado")
        c = Cliente(0, nome, email, senha, fone)
        c.set_id_convenio(id_convenio)
        if foto is not None:
                    cadastrados = Service.cliente_listar()
                    cliente_salvo = next((cli for cli in cadastrados if cli.get_email() == email), None)
                    if cliente_salvo is not None:
                        caminho = Service.salvar_foto(foto, "cliente", cliente_salvo.get_id())
                        cliente_salvo.set_foto(caminho)
                        ClienteDAO().atualizar(cliente_salvo)
        ClienteDAO().inserir(c)
    @staticmethod
    def cliente_listar():
        r=ClienteDAO().listar()
        r.sort(key = lambda obj : obj.get_nome())
        return r
    @staticmethod
    def cliente_listar_id(id):
        return ClienteDAO().listar_id(id)
    @staticmethod
    def cliente_listar_nome(nome):
        return ClienteDAO().listar_nome(nome)
    @staticmethod
    def cliente_atualizar(id, nome, email, senha, fone, id_convenio, foto=""):
        if email == "admin": raise ValueError("E-mail reservado para o administrador.")
        for obj in Service.cliente_listar():
            if obj.get_id() != id and obj.get_email() == email:
                raise ValueError("E-mail já ultilizado")
        for i in Service.profissional_listar():
                if i.get_id() != id and i.get_email() == email:
                    raise ValueError("E-mail já ultilizado")
        c = Cliente(id, nome, email, senha, fone, foto)
        c.set_id_convenio(id_convenio)
        ClienteDAO().atualizar(c)
    @staticmethod
    def cliente_excluir(id):
        for obj in Service.horario_listar():
            if obj.get_id_cliente() == id:
                raise ValueError("Cliente agendou um hórario: não é possível excluir")
        ClienteDAO().excluir(id)
    @staticmethod
    def cliente_criar_admin():
        for c in Service.cliente_listar():
            if c.get_email() == "admin": return 
        Service.cliente_inserir("admin", "admin", "1234", "fone", None, adm=True)
    @staticmethod
    def cliente_autenticar(email, senha):
        for c in Service.cliente_listar():
            if c.get_email() == email and c.get_senha() == senha:
                return {"id": c.get_id(), "nome": c.get_nome()}
        return None
    @classmethod
    def cliente_listar_pagamentos(cls, id_cliente):
        r = []
        for a in cls.atendimento_listar():
            h = cls.horario_listar_id(a.get_id_horario())
            if h and h.get_id_cliente() == id_cliente and False == a.get_pago():
                r.append(a)
        return r
#PROFISSIONAL
    @staticmethod
    def profissional_inserir(nome, email, especializacao, senha, foto=None):
        if email == "admin": raise ValueError("E-mail reservado para o administrador.")
        for obj in Service.cliente_listar():
            if obj.get_email() == email:
                raise ValueError("E-mail já ultilizado")
        for i in Service.profissional_listar():
                if i.get_email() == email:
                    raise ValueError("E-mail já ultilizado")
        p=Profissional(0, nome, email, especializacao, senha)
        ProfissionalDAO().inserir(p)
        if foto is not None:
            cadastrados = Service.profissional_listar()
            profissional_salvo = next((cli for cli in cadastrados if cli.get_email() == email), None)
            if profissional_salvo is not None:
                caminho = Service.salvar_foto(foto, "profissional", profissional_salvo.get_id())
                profissional_salvo.set_foto(caminho)
                ProfissionalDAO().atualizar(profissional_salvo)

    @staticmethod
    def profissional_listar():
        r=ProfissionalDAO().listar()
        r.sort(key = lambda obj : obj.get_nome())
        return r
    @staticmethod
    def profissional_listar_id(id):
        return ProfissionalDAO().listar_id(id)
    @staticmethod
    def profissional_listar_nome(nome):
        return ProfissionalDAO().listar_nome(nome)
    @staticmethod
    def profissional_atualizar(id, nome, email, especializacao, senha):
        if email == 'admin': raise ValueError("E-mail reservado para o administrador.")
        for obj in Service.cliente_listar():
            if obj.get_email() == email and obj.get_id() != id:
                raise ValueError("E-mail já ultilizado")
        for i in Service.profissional_listar():
                if i.get_email() == email and i.get_id() != id:
                    raise ValueError("E-mail já ultilizado p")
        obj=Profissional(id, nome, email, especializacao, senha)
        ProfissionalDAO().atualizar(obj)
    @staticmethod
    def profissional_excluir(id):
        for obj in Service.horario_listar():
            if obj.get_id_profissional() == id:
                raise ValueError("Profissional tem hórario: não é possível excluir")
        ProfissionalDAO().excluir(id)
    @staticmethod
    def profissionl_autenticar(email, senha):
        for p in Service.profissional_listar():
            if p.get_email() == email and p.get_senha() == senha:
                return {"id": p.get_id(), "nome": p.get_nome()}
    #  def horario_profissional_listar_agenda(profissional_id):
    #      r = []
    #      for h in Service.horario_listar():
    #          if h.get_data() >= agora and h.get_confirmado() == False \
    #          and h.get_id_cliente() == None and h.get_id_profissional() == id_profissional:
    #              r.append(h)
    #     r.sort (key = lambda h : h.get_data())
    #     return r
#HORARIO
    @staticmethod
    def horario_inserir(data, confirmado, id_cliente, id_servico, id_profissional):
        if data < datetime.now(): raise ValueError('Data não pode estar no passado')
        for h in Service.horario_listar():
            if data == h.get_data() and id_profissional == h.get_id_profissional():
                raise ValueError("O profissional não pode atender simultaneamente.")
        c= Horario(0, data)
        c.set_confirmado(confirmado)
        c.set_id_cliente(id_cliente)
        c.set_id_servico(id_servico)
        c.set_id_profissional(id_profissional)
        horarioDAO().inserir(c) 
    @staticmethod
    def horario_listar():
        r=horarioDAO().listar()
        r.sort(key = lambda obj : obj.get_data())
        return r
    @staticmethod
    def horario_filtrar_profissional(id_profissional):
        r=[]
        for h in Service.horario_listar():
            if h.get_id_profissional() == id_profissional:
                r.append(h)
        return r
    @staticmethod
    def horario_listar_disponiveis(id_profissional):
        r = []
        agora = datetime.now()
        for h in Service.horario_listar():
            if h.get_data() >= agora and h.get_confirmado() == False \
            and h.get_id_cliente() == None and h.get_id_profissional() == id_profissional:
                r.append(h)
        r.sort (key = lambda h : h.get_data())
        return r
    @staticmethod
    def horario_confirmar_servico(id_profissional):
        r = []
        for h in Service.horario_listar():
            if h.get_confirmado() == False \
            and h.get_id_cliente() != None and h.get_id_profissional() == id_profissional:
                r.append(h)
        r.sort (key = lambda h : h.get_data())
        return r
    @staticmethod
    def horario_listar_id(id):
        return horarioDAO().listar_id(id)
    @staticmethod
    def horario_atualizar(id, data, confirmado, id_cliente, id_servico, id_profissional):
        for h in Service.horario_listar():
            if id != h.get_id() and data == h.get_data() and id_profissional == h.get_id_profissional():
                raise ValueError("O profissional não pode atender simultaneamente.")
        c= Horario(id, data)
        c.set_confirmado(confirmado)
        c.set_id_cliente(id_cliente)
        c.set_id_servico(id_servico)
        c.set_id_profissional(id_profissional)
        horarioDAO().atualizar(c)
    @staticmethod
    def horario_excluir(id):
        for h in Service.horario_listar():
            if h.get_id() == id and h.get_confirmado() == True:
                raise ValueError("Não pode excluir esse horário: Horário já agendado.")
        horarioDAO().excluir(id)
    @staticmethod
    def horario_abrir_minha_agenda(data, horario_inicial, horario_final, intervalo, id_profissional):
        data_inicio = datetime.strptime(data +" "+ horario_inicial, "%d/%m/%Y %H:%M")        
        data_fim = datetime.strptime(data +" "+ horario_final, "%d/%m/%Y %H:%M")        
        delta = timedelta(minutes = intervalo)
        x=data_inicio
        while x<= data_fim:
            Service.horario_inserir(x, False, None, None, id_profissional)
            x = x+delta
    @staticmethod
    def horario_visualizar_minha_agenda(id_profissional):
        r = []
        for h in Service.horario_listar():
            if h.get_id_profissional() == id_profissional:
                r.append(h)
        r.sort (key = lambda h : h.get_data())
        return r
    @staticmethod
    def horario_visualizar_meus_servicos(id_cliente):
        r = []
        for h in Service.horario_listar():
            if h.get_id_cliente() == id_cliente:
                r.append(h)
        r.sort (key = lambda h : h.get_data())
        return r
    @staticmethod
    def horarios_hoje_listar():
        r = []
        for h in Service.horario_listar():
            if h.get_data().strftime("%d/%m/%Y") == datetime.now().strftime("%d/%m/%Y") and h.get_confirmado() == True :
                r.append(h)
        r.sort (key = lambda h : h.get_data())
        return r
    def horario_visualizar_profissional_agenda(id_profissional):
        r = []
        for h in Service.horario_listar():
            if h.get_id_profissional() == id_profissional:
                r.append(h)
        r.sort (key = lambda h : h.get_data())
        return r
    @staticmethod
    def total_atendimentos(data_inicial: date, data_final: date):
        r = ProfissionalDAO().listar()
        r.sort(key=lambda obj: obj.get_nome().casefold())

        dic = {}
        nomes = {}
        for obj in r:
            prof_id = obj.get_id()
            dic[prof_id] = 0
            nomes[prof_id] = obj.get_nome()

        horarios = horarioDAO().listar()
        for h in horarios:
            if not h.get_confirmado():
                continue

            id_prof = h.get_id_profissional()
            if id_prof not in dic:
                continue

            raw_data = h.get_data()
            if isinstance(raw_data, datetime):
                data_h = raw_data.date()
            elif isinstance(raw_data, str):
                data_h = datetime.fromisoformat(raw_data).date()
            else:
                data_h = raw_data

            if data_inicial <= data_h <= data_final:
                dic[id_prof] += 1

        list_prof = []
        for prof_id, qtd in dic.items():
            list_prof.append({
                "id": prof_id,
                "nome": nomes[prof_id],
                "quantidade": qtd,
            })

        return list_prof
#ATENDIMENTO
    @staticmethod
    def atendimento_inserir(data, queixa_principal, historico_saude, avaliacao, prescricao, id_horario, total, pago):
        obj = Atendimento(0, data, queixa_principal, historico_saude, avaliacao, prescricao, id_horario,  total, pago)
        AtendimentoDAO().inserir(obj)
    @staticmethod
    def atendimento_listar():
        r=AtendimentoDAO().listar()
        r.sort(key = lambda obj : obj.get_avaliacao())
        return r
    @staticmethod
    def atendimento_atualizar(id, data, queixa_principal, historico_saude, avaliacao, prescricao, id_horario, total, pago):
        obj = Atendimento(id, data, queixa_principal, historico_saude, avaliacao, prescricao, id_horario, total, pago)
        AtendimentoDAO().atualizar(obj)
    @staticmethod
    def atendimento_excluir(id):
        AtendimentoDAO().excluir(id)
#CONVENIO
    @staticmethod
    def convenio_inserir(nome, contato, fone):
        obj = Convenio(0, nome, contato, fone)
        ConvenioDAO().inserir(obj)
    @staticmethod
    def convenio_listar():
        r=ConvenioDAO().listar()
        r.sort(key = lambda obj : obj.get_nome())
        return r
    @staticmethod
    def convenio_atualizar(id, nome, contato, fone):
        obj = Convenio(id, nome, contato, fone)
        ConvenioDAO().atualizar(obj)
    @staticmethod
    def convenio_excluir(id):
        ConvenioDAO().excluir(id)
#Atentimento Itens - vai_que_pede..
    @staticmethod
    def atendimentoitens_inserir(id_atendimento, id_servico, quantidade, valor):
        obj = AtendimentoItens(0, id_atendimento, id_servico, quantidade, valor)
        AtendimentoItensDAO().inserir(obj)
    @staticmethod
    def atendimentoitens_listar():
        r=AtendimentoItensDAO().listar()
        r.sort(key = lambda obj : obj.get_valor())
        return r
    @staticmethod
    def atendimentoitens_atualizar(id, id_atendimento, id_servico, quantidade, valor):
        obj = AtendimentoItens(id, id_atendimento, id_servico, quantidade, valor)
        AtendimentoItensDAO().atualizar(obj)
    @staticmethod
    def atendimentoitens_excluir(id):
        AtendimentoItensDAO.excluir(id)
#IMG
    @staticmethod
    def salvar_foto(uploaded_file, prefixo: str, user_id: int | str) -> str:
        Service.PASTA_FOTOS.mkdir(parents=True, exist_ok=True)
        ext = Path(uploaded_file.name).suffix.lower()
        if ext not in {".png", ".jpg", ".jpeg", ".webp"}:
            ext = ".png"
        destino = Service.PASTA_FOTOS / f"{prefixo}_{user_id}{ext}"
        destino.write_bytes(uploaded_file.getvalue())
        return str(destino).replace("\\", "/")

    @staticmethod
    def obter_foto(caminho: str | None) -> str:
        if caminho and Path(caminho).is_file():
            return caminho
        return Service.SEM_FOTO