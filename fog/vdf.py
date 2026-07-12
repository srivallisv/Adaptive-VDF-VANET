class AdaptiveVDF:


    def __init__(self, modulus):

        self.N = modulus



    def evaluate(
            self,
            challenge,
            delay_parameter
    ):

        x = challenge % self.N

        y = x


        for _ in range(delay_parameter):

            y = (y*y) % self.N


        return y



    def verify(
            self,
            challenge,
            delay_parameter,
            received_output
    ):


        expected = self.evaluate(

            challenge,

            delay_parameter

        )


        return expected == received_output