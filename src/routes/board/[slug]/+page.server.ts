import type {PageServerLoad} from "./$types";
import { getBoardById, getNotes } from "$lib/api";

export const load: PageServerLoad = async ({params}) => {
	if (!parseInt(params.slug)) {
		throw new Error("this doesn't seem valid");
	}

	const board = await getBoardById(parseInt(params.slug));
	const notes = await getNotes(parseInt(params.slug));
	return {board, notes};
}
