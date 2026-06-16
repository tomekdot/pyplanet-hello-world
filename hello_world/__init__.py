from pyplanet.apps.config import AppConfig

class HelloWorld(AppConfig):
	name = 'hello_world'
	author = 'YourName'
	description = 'A simple Hello World PyPlanet app.'

	async def on_start(self):
		await super().on_start()
		await self.instance.chat('Hello from HelloWorld app!')
		await self.instance.chat('This is a simple example of a PyPlanet app.')
		await self.instance.chat('You can modify this app to suit your needs.')

	async def on_stop(self):
		await super().on_stop()
		await self.instance.chat('Goodbye from HelloWorld app!')
		await self.instance.chat('Thank you for using this app.')
		await self.instance.chat('See you next time!')

	