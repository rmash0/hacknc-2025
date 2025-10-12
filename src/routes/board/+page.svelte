<script lang="ts">
	import Card from '$lib/Card.svelte';
	import trashIcon from '$lib/assets/trash-solid-full.svg';

	let container: HTMLDivElement;

	const cards = [
		{ id: '01', name: 'test', content: 'this is content on the card' },
		{ id: '02', name: 'test', content: 'this is also content on the card' },
		{ id: '03', name: 'test', content: 'this is more content on the card' }
	];
</script>

<div id="main" bind:this={container}>
	{#each cards as card (card.id)}
		<Card id={card.id} name={card.name} content={card.content} {container} />
	{/each}
</div>

<div class="toolbar">
	<img src={trashIcon} alt="Trash bin" />
</div>

<style>
	#main {
		aspect-ratio: 4 / 3;
		width: 100%;
		border: 1px solid black;
	}

	.toolbar,
	.toolbar > * {
		height: 2em;
	}
</style>
