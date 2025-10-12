<script lang="ts">
	import { onMount } from 'svelte';
	import invariant from 'tiny-invariant';

	export let id = (Math.random() + 1).toString(36).substring(7);
	export let container: HTMLDivElement;
	export let name = 'card_name';
	export let content = 'content';
	export let position = [0, 0];

	let element: HTMLDivElement;
	let header: HTMLDivElement;

	onMount(() => {
		draggable(element);
	});

	function draggable(element: HTMLDivElement) {
		header.addEventListener('mousedown', (e) => {
			const offsetX = e.clientX - parseInt(window.getComputedStyle(element).left);
			const offsetY = e.clientY - parseInt(window.getComputedStyle(element).top);

			function mouseMoveHandler(e: MouseEvent) {
				e = e || window.event;

				const elementWidth = element.clientWidth;
				const elementHeight = element.clientHeight;
				const containerOffsetX = container.offsetLeft;
				const containerOffsetY = container.offsetTop;
				const containerWidth = container.clientWidth + containerOffsetX;
				const containerHeight = container.clientHeight + containerOffsetY;

				console.log(container);
				console.log(elementWidth, elementHeight);

				let newX = e.clientX - offsetX;
				let newY = e.clientY - offsetY;

				if (newX < containerOffsetX) newX = containerOffsetX;
				if (newY < containerOffsetY) newY = containerOffsetY;
				if (newX + elementWidth > containerWidth) newX = containerWidth - elementWidth;
				if (newY + elementHeight > containerHeight) newY = containerHeight - elementHeight;

				element.style.top = newY + 'px';
				element.style.left = newX + 'px';
			}

			function reset() {
				window.onmousemove = null;
				window.onmouseup = null;
			}

			window.onmousemove = mouseMoveHandler;
			window.onmouseup = reset;
		});
	}
</script>

<div {id} class="card" bind:this={element} style={`left:${position[0]}`}>
	<div class="header" bind:this={header}>drag me!</div>
	<p contenteditable="true">
		{content}
	</p>
</div>

<style>
	.card {
		border: 1px solid black;
		width: max-content;
		max-width: 24ch;
		max-height: 24ch;
		overflow-wrap: break-word;
		position: absolute;
		background: white;
	}

	.header {
		cursor: pointer;
		user-select: none;
	}

	p {
		margin: 1ch;
	}

	.header {
		background: lightgrey;
	}
</style>
