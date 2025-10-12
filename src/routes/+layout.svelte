<script lang="ts">
	import favicon from '$lib/assets/favicon.svg';
	import settingsIcon from '$lib/assets/gear-solid-full.svg';

	let { children } = $props();

	let settingsModal: HTMLDialogElement;

	let theme = $state('default');
	let themeData = $derived((await import(`$lib/themes/${theme}.json`))['default']);
	let themeVars = $derived(
		Object.entries(themeData)
			.map(([key, value]) => `--${key}: ${value}`)
			.join(';')
	);

	$effect(() => {
		document.documentElement.style = themeVars;
	});

	$inspect(themeData, themeVars);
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
		<option value="default">Default</option>
		<option value="minecraft">Minecraft</option>
	</select>
	<button onclick={() => settingsModal.close()}>Close</button>
</dialog>

{@render children?.()}

<style>
	:global(body) {
		background: var(--background, white);
		image-rendering: pixelated;

		display: flex;
		align-items: center;
		min-height: 100vh;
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
