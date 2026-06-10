Feature: Securities feature

        Scenario: To check how many IBM securities to buy/sell to achieve 0 target variance
        Given  Total asset value = 100% and Security Type = IBM
        And      Target % = 20 and unit Price = 150 and Current % = 10 and Target variance = -10
        When  Current % < Target %
        Then  67 shares to buy to achieve 0 target variance for IBM


        Scenario: To check how many MSFT securities to buy/sell to achieve 0 target variance
        Given  Total asset value = 100% and Security Type = MSFT
        And      Target % = 20 and unit Price = 90 and Current % = 20
        When  Current % = Target %
        Then    0 shares to buy/sell to achieve 0 target variance for MSFT


        Scenario: To check how many ORCL securities to buy/sell to achieve 0 target variance
        Given  Total asset value = 100% and Security Type = ORCL
        And      Target % = 20 and unit Price = 220 and Current % = 30 and Target variance = 10
        When  Current % > Target %
        Then    45 shares to sell to achieve 0 target variance for ORCL

        Scenario: To check how many AAPL securities to buy/sell to achieve 0 target variance
        Given  Total asset value = 100% and Security Type = AAPL
        And      Target % = 20 and unit Price = 450 and Current % = 20
        When  Current % = Target %
        Then    0 shares to buy/sell to achieve 0 target variance for AAPL

        Scenario: To check how many HD  securities to buy/sell to achieve 0 target variance
        Given  Total asset value = 100% and Security Type = HD
        And      Target % = 20 and unit Price = 70 and Current % = 20
        When  Current % = Target %
        Then    0 shares to buy/sell to achieve 0 target variance for HD



