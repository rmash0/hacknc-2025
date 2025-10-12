<script lang="ts">
	import favicon from '$lib/assets/favicon.svg';
	import settingsIcon from '$lib/assets/gear-solid-full.svg';
	import themesList from '$lib/themes/_listing.json';
	import { setContext } from 'svelte';

	let { children } = $props();

	let settingsModal: HTMLDialogElement;

	let theme = $state('default');
	setContext('theme', () => theme);

	let themeData = $derived((await import(`$lib/themes/${theme}.json`))['default']);

	let themeCSS = $derived(
		Object.entries(themeData.css)
			.map(([key, value]) => `--${key}: ${value}`)
			.join(';')
	);

	let themeAudio = $derived(themeData.audio);

	$effect(() => {
		document.documentElement.style = themeCSS;
		if (themeAudio['theme-change']) {
			new Audio(themeAudio['theme-change']).play();
		}
	});
</script>

<svelte:head>
	<link rel="icon" href={favicon} />
</svelte:head>

<div id="settings">
	<button onclick={() => settingsModal.showModal()}>
		<img src={settingsIcon} alt="" />
	</button>
</div>

<dialog id="settings-modal" bind:this={settingsModal}>
	<label for="theme">Theme</label>
	<select id="theme" name="theme" bind:value={theme}>
		{#each themesList as theme (theme.id)}
			<option value={theme.id}>{theme.name}</option>
		{/each}
	</select>
	<button onclick={() => settingsModal.close()}>Close</button>
</dialog>

{@render children?.()}

<style>
	:global(body) {
		background: var(--background, white);
		image-rendering: pixelated;
		font-family: var(--font-family, serif);

		display: flex;
		align-items: center;
		min-height: 1080px;
		-webkit-touch-callout: none;
		-webkit-user-select: none;
		-moz-user-select: none;
		-ms-user-select: none;
		user-select: none;    
	}

	#settings {
		position: fixed;
		left: 1em;
		top: 1em;
		height: 4em;
	}

	button > img {
		height: 2em;
	}
</style>
