<!-- src/lib/Card.svelte -->

<script lang="ts">
	import { onMount } from 'svelte';
	import { updateNote } from './api';

	let {
		id,
		container,
		deleteCard,
		trashHovered = false,
		initPosition,
		name = 'card_name',
		content = 'content'
	} = $props();

	let position = $state(initPosition || [520, 320]);

	let element: HTMLDivElement;
	let header: HTMLDivElement;
	let paragraph: HTMLParagraphElement;

	onMount(() => {
		draggable(element);
		paragraph.addEventListener('focusout', (e) => {
			updateNote(id, { content: paragraph.textContent });
		});
	});

	function draggable(element: HTMLDivElement) {
		header.addEventListener('mousedown', (e) => {
			const offsetX = e.clientX - parseInt(window.getComputedStyle(element).left);
			const offsetY = e.clientY - parseInt(window.getComputedStyle(element).top);

			function mouseMoveHandler(e: MouseEvent) {
				e = e || window.event;

				const elementWidth = element.clientWidth;
				const elementHeight = element.clientHeight;
				const borderWidth = parseInt(getComputedStyle(element).borderWidth);
				const containerOffsetX = -0.085 * elementWidth - borderWidth;
				const containerOffsetY = -0.085 * elementHeight - borderWidth;
				const containerWidth = container.clientWidth + containerOffsetX - 1;
				const containerHeight = container.clientHeight + containerOffsetY - 1;

				console.log(container);
				console.log(elementWidth, elementHeight);

				let newX = e.clientX - offsetX;
				let newY = e.clientY - offsetY;

				if (newX < containerOffsetX) newX = containerOffsetX;
				if (newY < containerOffsetY) newY = containerOffsetY;
				if (newX + elementWidth > containerWidth) newX = containerWidth - elementWidth;
				if (newY + elementHeight > containerHeight) newY = containerHeight - elementHeight;

				position[0] = newX;
				position[1] = newY;
			}

			function reset() {
				window.onmousemove = null;
				window.onmouseup = null;

				if (trashHovered) {
					deleteCard(id);
				} else {
					updateNote(id, { x: position[0], y: position[1] });
				}
			}

			window.onmousemove = mouseMoveHandler;
			window.onmouseup = reset;
		});
	}
</script>

<div {id} class="card" bind:this={element} style={`left:${position[0]}px;top:${position[1]}px`}>
	<div class="header" bind:this={header}>
		Note <button onclick={() => deleteCard(id)}>X</button>
	</div>
	<p contenteditable="true" bind:this={paragraph}>
		{content}
	</p>
</div>

<style>
	.card {
		border: var(--card-border);
		border-image: var(--card-border-image);
		width: max-content;
		width: 24ch;
		height: 24ch;
		aspect-ratio: 1/1;
		overflow-wrap: break-word;
		overflow: hidden;
		position: absolute;
		background: var(--card-background, lightgrey);
		color: var(--text-color, black);
		margin: 2ch;
	}

	p {
		height: calc(100% - 6ch);
	}

	.header {
		display: flex;
		justify-content: space-between;
		align-items: center;
		cursor: move;
		color: var(--header-text-color, var(--text-color, black));
		user-select: none;
		position: sticky;
		left: 0;
		right: 0;
		top: 0;
		padding: 1ch;
		background: var(--header-background, #0002);
	}

	p {
		margin: 1ch;
	}
</style>
