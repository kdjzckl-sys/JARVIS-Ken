import { create } from 'zustand';
import { CharacterState } from '../../types';

/**
 * View state only — selection, hover, and the per-frame screen projection of
 * each character. Everything about what an agent is *doing* comes from the
 * feed, not from here, so there is exactly one place it can be wrong.
 *
 * Note what is NOT here: the character count. This module is imported (and so
 * initialised) before the roster fetch resolves, so any roster-derived value it
 * cached would be a stale zero forever. The scene reads that from the roster
 * directly, at construction, when it is known.
 */
export const useUiStore = create<CharacterState>()((set) => ({
  selectedNpcIndex: null,
  selectedPosition: null,
  hoveredNpcIndex: null,
  hoveredPoiId: null,
  hoveredPoiLabel: null,
  hoverPosition: null,
  npcScreenPositions: {},
  focusedZone: null,

  // Selecting a character always wins over an area: you asked for that agent.
  setSelectedNpc: (index: number | null) =>
    set({ selectedNpcIndex: index, selectedPosition: null, focusedZone: null }),

  setFocusedZone: (zone: string | null) => set({ focusedZone: zone, selectedNpcIndex: null }),

  setSelectedPosition: (pos: { x: number; y: number } | null) =>
    set({ selectedPosition: pos }),

  setHoveredNpc: (index: number | null, pos: { x: number; y: number } | null) =>
    set({ hoveredNpcIndex: index, hoverPosition: pos, hoveredPoiId: null, hoveredPoiLabel: null }),

  setHoveredPoi: (id: string | null, label: string | null, pos: { x: number; y: number } | null) =>
    set({ hoveredPoiId: id, hoveredPoiLabel: label, hoverPosition: pos, hoveredNpcIndex: null }),
}));
