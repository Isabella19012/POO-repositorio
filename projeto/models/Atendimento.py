from datetime import datetime
class Atendimento:
    def __init__(self, id, data, queixa_principal, historico_saude, avaliacao, prescricao, id_horario, total, pago):
        self.set_id(id)
        self.set_data(data)
        self.set_queixa_principal(queixa_principal)
        self.set_historico_saude(historico_saude)
        self.set_avaliacao(avaliacao)
        self.set_prescricao(prescricao)
        self.set_id_horario(id_horario)
        self.set_total(total)
        self.set_pago(pago) 
        
    def __str__(self):
        return f'{self.__id} - {self.__data} - {self.__queixa_principal} - {self.__historico_saude} - {self.__avaliacao} - {self.__prescricao} - {self.__id_horario}- {self.__total} - {self.__pago}'
    def set_id(self, id):
        if id<0: raise ValueError('O id não pode ser negativo')
        self.__id = id
    def set_data(self, dt):
        if dt > datetime.now(): raise ValueError('Não pode estar no futuro')
        self.__data = dt
    def set_queixa_principal(self, qx):
        if qx == '': raise ValueError('Deve ser texto.')
        self.__queixa_principal = qx
    def set_historico_saude(self, hs):
        if hs == '': raise ValueError('Deve ser texto.')
        self.__historico_saude = hs
    def set_avaliacao(self, hs):
        if hs == '': raise ValueError('Deve ser texto.')
        self.__avaliacao = hs
    def set_prescricao(self, hs):
        if hs == '': raise ValueError('Deve ser texto.')
        self.__prescricao = hs
    def set_id_horario(self, id):
        if id<=0: raise ValueError('O id não pode ser negativo')
        self.__id_horario = id
    def set_total(self, total):
        if total < 0: raise ValueError('Total não pode ser menor que 0')
        self.__total = total
    def set_pago(self, pg):
        # if pg != False or pg != True: raise ValueError('Você tem que ')
        self.__pago = pg
    def get_id(self): return self.__id
    def get_data(self): return self.__data
    def get_queixa_principal(self): return self.__queixa_principal
    def get_historico_saude(self): return self.__historico_saude
    def get_avaliacao(self): return self.__avaliacao
    def get_prescricao(self):return self.__prescricao
    def get_id_horario(self): return self.__id_horario
    def get_total(self): return self.__total
    def get_pago(self): return self.__pago
    def to_json(self):
        return {
            "id": self.__id,
            "data": self.__data.strftime("%d/%m/%Y %H:%M"),
            "queixa_principal": self.__queixa_principal,
            "historico_saude": self.__historico_saude,
            "avaliacao": self.__avaliacao,
            "prescricao": self.__prescricao,
            "id_horario": self.__id_horario,
            "total": self.__total,
            "pago": self.__pago
        }

    @staticmethod
    def from_json(dic):
        return Atendimento(
            dic["id"],
            datetime.strptime(dic["data"], "%d/%m/%Y %H:%M"),
            dic["queixa_principal"],
            dic["historico_saude"],
            dic["avaliacao"],
            dic["prescricao"],
            dic["id_horario"],
            dic["total"],
            dic["pago"]
        )