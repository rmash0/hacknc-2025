<!-- src/routes/board/+page.svelte -->

<script lang="ts">
	import Card from '$lib/Card.svelte';
	import addIcon from '$lib/assets/plus-solid-full.svg';
	import trashIcon from '$lib/assets/trash-solid-full.svg';
	import { getContext, onMount } from 'svelte';
	import type { PageProps } from '../$types';
	import { createNote, deleteNote } from '$lib/api';

	let { data }: PageProps = $props();

	let theme = getContext('theme');
	let themeData = $derived((await import(`$lib/themes/${theme()}.json`))['default']);
	let themeAudio = $derived(themeData.audio);
	let themeIcons = $derived(themeData.icons);

	let container: HTMLDivElement = $state();

	let cards = $state(data.notes);

	let trashHovered = $state(false);

	async function addCard() {
		const newNote = await createNote(data.board.id, 'content goes here', 520, 320);

		cards.push({
			id: newNote.id,
			name: 'test',
			content: newNote.content,
			x: 520,
			y: 320
		});
	}

	async function deleteCard(id: string) {
		await deleteNote(parseInt(id));
		cards = cards.filter((a) => a.id !== id);

		if (themeAudio['card-delete']) {
			new Audio(themeAudio['card-delete']).play();
		}
	}

	onMount(() => {
		document.addEventListener('keydown', escapeCard);
	});

	function escapeCard(event: KeyboardEvent) {
		if (event.key == 'Enter' || event.key == 'Escape') {
			event.preventDefault();
			(document.activeElement as HTMLElement).blur();
		}
	}
</script>

<div id="main" bind:this={container}>
	{#each cards as card (card.id)}
		<Card
			id={card.id}
			name={card.name}
			content={card.content}
			initPosition={[card.x, card.y]}
			{container}
			{deleteCard}
			{trashHovered}
		/>
	{/each}

	<!-- svelte-ignore a11y_no_static_element_interactions -->
	<div
		id="trash"
		aria-dropeffect="move"
		onmouseenter={() => (trashHovered = true)}
		onmouseleave={() => (trashHovered = false)}
	>
		<img src={themeIcons?.trash || trashIcon} alt="Trash" />
	</div>
</div>

<div id="toolbar">
	<button onclick={addCard}>
		<img src={addIcon} alt="Add card" />
	</button>
</div>

<style>
	#main {
		aspect-ratio: 4 / 3;
		width: 1280px;
		border: var(--canvas-border, 2px solid black);
		border-image: var(--canvas-border-image);
		background: var(--canvas-background);
		position: relative;
		margin: auto;
		box-shadow: var(--canvas-shadow);
	}

	#toolbar {
		position: fixed;
		display: inline-flex;
		align-self: end;
		justify-content: space-between;
		align-items: center;
		left: 1em;
		bottom: 1em;
		/* width: 100vw; */
	}

	#trash {
		position: absolute;
		left: 1em;
		top: 1em;
	}

	#toolbar,
	#toolbar > * {
		height: 4em;
	}

	#trash,
	#trash > * {
		height: 4em;
	}

	button > img {
		height: 2em;
	}
</style>
