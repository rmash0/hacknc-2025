<!-- src/routes/board/+page.svelte -->

<script lang="ts">
	import Card from '$lib/Card.svelte';
	import addIcon from '$lib/assets/plus-solid-full.svg';
	import trashIcon from '$lib/assets/trash-solid-full.svg';
	import { getContext, onMount } from 'svelte';

	let theme = getContext('theme');
	let themeData = $derived((await import(`$lib/themes/${theme()}.json`))['default']);
	let themeAudio = $derived(themeData.audio);
	let themeIcons = $derived(themeData.icons);

	$inspect(themeData);

	let container: HTMLDivElement;

	let cards = $state([
		{ id: '01', name: 'test', content: 'this is content on the card' },
		{ id: '02', name: 'test', content: 'this is also content on the card' },
		{ id: '03', name: 'test', content: 'this is more content on the card' }
	]);

	let trashHovered = $state(false);

	function addCard() {
		cards.push({
			id: (Math.random() + 1).toString(36).substring(7),
			name: 'test',
			content: 'content goes here'
		});
	}

	function deleteCard(id: string) {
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
			{container}
			{deleteCard}
			{trashHovered}
		/>
	{/each}
</div>

<div id="toolbar">
	<button onclick={addCard}>
		<img src={addIcon} alt="Add card" />
	</button>
</div>

<!-- svelte-ignore a11y_no_static_element_interactions -->
<div
	id="trash"
	aria-dropeffect="move"
	onmouseenter={() => (trashHovered = true)}
	onmouseleave={() => (trashHovered = false)}
>
	<img src={themeIcons?.trash || trashIcon} alt="Trash" />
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
		position: fixed;
		display: inline-flex;
		align-self: end;
		justify-content: space-between;
		align-items: center;
		right: 1em;
		bottom: 1em;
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
