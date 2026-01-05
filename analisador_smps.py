import sys
import pandas as pd
print(pd.__version__)
import matplotlib.pyplot as plt  # pyright: ignore[reportMissingModuleSource]
from tabulate import tabulate  # pyright: ignore[reportMissingModuleSource]


class AnalisadorFontesChaveadas:
    """
    Classe para análise completa de esquemas de fontes chaveadas (SMPS - Switched-Mode Power Supply)
    """
    
    def __init__(self):
        self.tipos_fontes = {
            'Buck': 'Conversor abaixador de tensão',
            'Boost': 'Conversor elevador de tensão',
            'Buck-Boost': 'Conversor abaixador/elevador',
            'Flyback': 'Conversor isolado com transformador',
            'Forward': 'Conversor direto com transformador',
            'Push-Pull': 'Conversor com dois transistores em oposição',
            'Half-Bridge': 'Conversor com ponte semicondutora',
            'Full-Bridge': 'Conversor com ponte completa'
        }
        
        self.componentes = {
            'Indutor': 'Armazena energia magnética',
            'Capacitor': 'Filtra e armazena energia',
            'Diodo': 'Permite fluxo unidirecional',
            'Transistor/MOSFET': 'Chaveamento principal',
            'Transformador': "Isolação e conversão de tensão",
            "CI Controlador": "Gera os sinais PWM",
            "Retificador": "Converte AC para DC"
        }
        
        self.parametros = {
            "Frequência": "20kHz a 1MHz (tipicamente)",
            "Eficiência": "70% a 95%",
            "Regulação": "<1% a 5%",
            "Ripple": "<1% da tensão nominal"
        }
        
    def mostrar_menu(self):
        """Exibe o menu principal"""
        print("\n" + "="*50)
        print("ANÁLISE DE FONTES CHAVEADAS (SMPS)".center(50))
        print("="*50)
        print("1. Tipos de Fontes Chaveadas")
        print("2. Componentes Principais")
        print("3. Parâmetros Característicos")
        print("4. Comparativo entre Topologias")
        print("5. Simular Operação Básica")
        print("6. Calculadora de Componentes para Buck Converter")
        print("7. Diagrama Esquemático Simplificado")
        print("8. Análise de Eficiência")
        print("9. Considerações de Projeto")
        print("10. Referências Bibliográficas")
        print("\n0. Sair")
        
    def executar(self):
        """Loop principal do programa"""
        while True:
            self.mostrar_menu()
            opcao = input("\nDigite sua opção: ")
            
            if opcao == "0":
                print("\nEncerrando o programa...")
                break
            elif opcao == "1":
                self.mostrar_tipos_fontes()
            elif opcao == "2":
                self.mostrar_componentes()
            elif opcao == "3":
                self.mostrar_parametros()
            elif opcao == "4":
                self.comparar_topologias()
            elif opcao == "5":
                self.simular_operacao()
            elif opcao == "6":
                self.calculadora_buck()
            elif opcao == "7":
                self.desenhar_diagrama()
            elif opcao == "8":
                self.analisar_eficiencia()
            elif opcao == "9":
                self.dicas_projeto()
            elif opcao == "10":
                self.referencias_bibliograficas()
            elif opcao == "11":
                self.gerar_saida_grafica()
            else:
                print("\nOpção inválida! Tente novamente.")

    def mostrar_tipos_fontes(self):
        """Exibe os tipos principais de fontes chaveadas"""
        print("\nTIPOS DE FONTES CHAVEADAS:")
        print("-"*40)
        for tipo, desc in self.tipos_fontes.items():
            print(f"{tipo}: {desc}")
        input("\nPressione Enter para continuar...")

    def mostrar_componentes(self):
        """Exibe os componentes principais"""
        print("\nCOMPONENTES PRINCIPAIS:")
        print("-"*40)
        for comp, func in self.componentes.items():
            print(f"{comp}: {func}")
        input("\nPressione Enter para continuar...")

    def mostrar_parametros(self):
        """Exibe parâmetros característicos"""
        print("\nPARÂMETROS CARACTERÍSTICOS:")
        print("-"*40)
        for param, valor in self.parametros.items():
            print(f"{param}: {valor}")
        input("\nPressione Enter para continuar...")

    def comparar_topologias(self):
        """Mostra tabela comparativa entre topologias"""
        dados = {
            "Topologia": ["Buck", "Boost", "Buck-Boost", "Flyback"],
            "Tensão Saída": ["Vout < Vin", "Vout > Vin", "+/- Vout", "+/- Vout"],
            "Isolação": ["Não", "Não", "Não", "Sim"],
            "Complexidade": ["Baixa", "Baixa", "Média", "Alta"],
            "Aplicação Típica": ["Reguladores DC-DC", 
                                 "Células fotovoltaicas",
                                 "Sistemas bateria",
                                 "Fontes isoladas"]
        }
        
        df = pd.DataFrame(dados)
        print("\nCOMPARATIVO ENTRE TOPOLOGIAS:")
        print(tabulate(df, headers='keys', tablefmt='grid', showindex=False))
        input("\nPressione Enter para continuar...")

    def simular_operacao(self):
        """Simula operação básica de um conversor Buck"""
        try:
            vin = float(input("\nDigite a tensão de entrada (V): "))
            vout = float(input("Digite a tensão desejada na saída (V): "))
            freq = float(input("Digite a frequência de chaveamento (kHz): "))
            freq *= 1000  # converte para Hz
            
            # Cálculo do duty cycle teórico
            duty_cycle = vout / vin if vin > vout else None
            
            if duty_cycle is None or duty_cycle > 1 or duty_cycle < 0:
                raise ValueError("Tensão de saída deve ser menor que a de entrada")
            
            periodo = 1/freq
            tempo_on = duty_cycle * periodo
            tempo_off = periodo - tempo_on
            
            # Simulação gráfica
            tempo = [0, tempo_on, tempo_on, periodo]
            sinal_pwm = [1, 1, 0, 0]
            
            plt.figure(figsize=(10, 4))
            plt.step(tempo, sinal_pwm, where='post')
            plt.title(f"Sinal PWM - Duty Cycle: {duty_cycle:.2f} ({duty_cycle*100:.1f}%)")
            plt.xlabel('Tempo (s)')
            plt.ylabel('Nível lógico')
            plt.grid(True)
            plt.yticks([0, 1])
            plt.show()
            
        except ValueError:
            print("\nValores inválidos! Verifique se Vout < Vin.")
        finally:
            input("\nPressione Enter para continuar...")

    def gerar_saida_grafica(self):
        """Gera e salva gráficos de exemplo (PWM e comparativo de topologias)."""
        # Exemplo PWM (usando valores típicos)
        vin = 12.0
        vout = 5.0
        freq = 100e3
        duty_cycle = vout / vin
        periodo = 1 / freq
        tempo_on = duty_cycle * periodo
        tempo = [0, tempo_on, tempo_on, periodo]
        sinal_pwm = [1, 1, 0, 0]

        fig1 = plt.figure(figsize=(8, 3))
        plt.step(tempo, sinal_pwm, where='post')
        plt.title(f"PWM Exemplo - Duty Cycle: {duty_cycle:.2f}")
        plt.xlabel('Tempo (s)')
        plt.ylabel('Nível lógico')
        plt.grid(True)
        plt.yticks([0, 1])
        pwm_path = 'pwm_example.png'
        fig1.savefig(pwm_path, bbox_inches='tight')
        plt.close(fig1)

        # Gráfico comparativo simples (exemplo)
        topologias = ['Buck', 'Boost', 'Buck-Boost', 'Flyback']
        complexidade = [1, 1, 2, 3]  # escala simples: 1-baixa,2-média,3-alta
        fig2 = plt.figure(figsize=(6, 4))
        plt.bar(topologias, complexidade, color=['tab:blue', 'tab:orange', 'tab:green', 'tab:red'])
        plt.title('Complexidade por Topologia (exemplo)')
        plt.ylabel('Complexidade (1-3)')
        topo_path = 'topologias_example.png'
        fig2.savefig(topo_path, bbox_inches='tight')
        plt.close(fig2)

        print(f"Gráficos gerados: {pwm_path}, {topo_path}")

    def calculadora_buck(self):
        """Calcula valores típicos para um conversor Buck"""
        try:
            vin = float(input("\nTensão de entrada (V): "))
            vout = float(input("Tensão desejada na saída (V): "))
            i_out_max = float(input("Corrente máxima na saída (A): "))
            freq_chav = float(input("Frequência de chaveamento (kHz): "))
            ripple_corr_indutor_percent = float(input("% ripple corrente no indutor: ") or 30)
            ripple_tensao_cap_percent = float(input("% ripple tensão no capacitor: ") or 5)

            freq_chav *= 1000  # converte kHz para Hz

            # Cálculos básicos
            duty_cycle = vout / vin
            delta_i_l_max = i_out_max * ripple_corr_indutor_percent / 100
            delta_v_c_max = vout * ripple_tensao_cap_percent / 100

            # Cálculo do indutor crítico
            l_min_honry = ((vin - vout) * duty_cycle) / (delta_i_l_max * freq_chav)

            # Cálculo do capacitor mínimo
            c_min_farad = delta_i_l_max / (8 * freq_chav * delta_v_c_max)

            # Exibição dos resultados
            resultados_df = pd.DataFrame({
                "Parâmetro Calculado": [f"{val:.4g}" for val in [l_min_honry, c_min_farad]],
                "Unidade": ["H", "F"]
            }, index=["Indutor mínimo", "Capacitor mínimo"])

            resultados_df["Valores comerciais típicos"] = ["µH a mH", "µF"]

            resultados_df.insert(2, "Descrição",
                                ["Indutância mínima requerida",
                                 "Capacitância mínima requerida"])

            print(tabulate(resultados_df,
                          headers=resultados_df.columns,
                          tablefmt="grid"))

        except ZeroDivisionError:
            print('\033[31mErro: Divisão por zero!\033[m')
        except ValueError as e:
            if str(e) == "could not convert string to float:":
                msg = '\033[31mErro: Entrada inválida! Digite apenas números.\033[m'
            else:
                msg = f'\033[31mErro: {str(e)}\033[m'
            print(msg)
        finally:
            input('\nPressione ENTER.')

    def desenhar_diagrama(self):
        """Placeholder para desenho de diagrama"""
        pass

    def analisar_eficiencia(self):
        """Placeholder para análise de eficiência"""
        pass

    def dicas_projeto(self):
        """Placeholder para dicas de projeto"""
        pass

    def referencias_bibliograficas(self):
        """Placeholder para referências bibliográficas"""
        pass


if __name__ == "__main__":
    analisador = AnalisadorFontesChaveadas()
    if '--gen-graphics' in sys.argv:
        analisador.gerar_saida_grafica()
    else:
        analisador.executar()
