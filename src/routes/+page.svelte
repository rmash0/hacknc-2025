<!-- src/routes/page.svelte -->

<script lang="ts">
	import { createBoard } from '$lib/api';
	import { onMount } from 'svelte';

	let form: HTMLFormElement;
	let submit: HTMLButtonElement;
	let buttonContent = $state('Create Board');

	onMount(() => {
		form.addEventListener('submit', async (e) => {
			e.preventDefault();

			const [boardName, boardPassword, boardPrivate] = form.elements;

			const data = {
				name: (boardName as HTMLInputElement).value,
				password: (boardPassword as HTMLInputElement).value ?? null,
				private: (boardPrivate as HTMLInputElement).checked
			};

			submit.disabled = true;
			buttonContent = 'Creating…';

			const response = createBoard(data.name, data.private, data.password)
				.then((res) => {
					submit.disabled = false;
					submit.onclick = () => {
						location.href = '/board/' + res.id;
					};
					buttonContent = `Board ${res.id} created! Click to continue…`;
				})
				.catch((e) => {
					console.error(e);
					buttonContent = 'Something went wrong!';
				});
		});
	});
</script>

<main>
	<img src="/logo.png">
	<h1>Welcome to RetroBoards</h1>

	<form action="#" bind:this={form}>
		<!-- <div class="inputs"> -->
			<label
				>Board Name:
				<input type="text" name="board-name" required />
			</label>

			<label
				>Password:
				<input type="password" name="board-password" />
			</label>
		<!-- </div> -->

		<label>
			Private?
			<input type="checkbox" name="board-private" />
		</label>

		<button bind:this={submit} type="submit">{buttonContent}</button>
	</form>
</main>

<style>
	main,
	form {
		display: flex;
		flex-direction: column;
		gap: 1ch;
		margin: auto;
	}

	main {
		padding: 4ch;
		background: #fffb;
		backdrop-filter: blur(8px);
		display: center;
		margin: auto;
	}

	img {
		height: 50%;
		width: auto;
		margin: auto;
	}

	label:has(input[type="text"]), label:has(input[type="password"]) {
	  display: flex;
		gap: 1ch;
	}

	input {
	 flex-grow: 1;
	}

	button {
		padding: 1ch;
	}
</style>
