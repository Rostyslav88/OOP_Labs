class TariffPlan:
    def get_price(self, units):
        pass

class StandardVoiceTariff(TariffPlan):
    def get_price(self, minutes):
        return minutes * 1.5

class MobileDataTariff(TariffPlan):
    def get_price(self, megabytes):
        return megabytes * 0.2

class RoamingTariff(TariffPlan):
    def get_price(self, minutes):
        return minutes * 5.0

class CallBillingSystem:
    def calculate_total(self, tariff: TariffPlan, units):
        return tariff.get_price(units)

billing = CallBillingSystem()

print("Вартість базового тарифу (10 хв):", billing.calculate_total(StandardVoiceTariff(), 10))
print("Вартість інтернет тарифу (50 МБ):", billing.calculate_total(MobileDataTariff(), 50))
print("Вартість роумінгу (10 хв):", billing.calculate_total(RoamingTariff(), 10))