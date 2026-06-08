
class PaymentData:    
    
    def generate_payment_request_body(self, payment_id, amount):

        payload = {
                "id": payment_id,
                "sum": {
                    "amount": amount,
                    "currency": "643"
                },
                "paymentMethod": {
                    "type": "Account",
                    "accountId": "643"
                },
                "fields": {
                    "extra_to_bik":"044525201",
                    "requestProtocol":"qw1",
                    "city":"МОСКВА",
                    "name":"ПАО АКБ \"АВАНГАРД\"",
                    "to_bik":"044525201",
                    "urgent":"0",
                    "to_kpp":"772111001",
                    "is_commercial":"1",
                    "nds":"НДС не облагается",
                    "goal":" Оплата товара по заказу №090738231",
                    "from_name_p":"Николаевич",
                    "from_name":"Иван",
                    "from_name_f":"Михайлов",
                    "info":"Коммерческие организации",
                    "to_name":"ООО \"Технический Центр ДЕЛЬТА\"",
                    "to_inn":"7726111111",
                    "account":"40711100000012321",
                    "toServiceId":"1717"
                },
                "comment": "Autotest payment"
            }
        
        return payload
