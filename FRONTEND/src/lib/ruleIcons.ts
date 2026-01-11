/**
 * Maps rule labels to icon paths
 * All icons are in /public/icons/
 * Fallback icon is used for unknown rules
 */

const ICON_BASE_PATH = "/icons";

export const getRuleIcon = (ruleLabel: string): string => {
  const label = ruleLabel.trim();

  // Country flags
  const countryIcons: Record<string, string> = {
    "India": "flags/india.png",
    "Australia": "flags/australia.png",
    "England": "flags/england.png",
    "Pakistan": "flags/pakistan.webp",
    "South Africa": "flags/south-africa.webp",
    "New Zealand": "flags/new-zealand.webp",
    "Sri Lanka": "flags/sri-lanka.webp",
    "Bangladesh": "flags/bangladesh.webp",
    "Afghanistan": "flags/afghanistan.png",
    "West Indies": "flags/west-indies.png",
  };

  // IPL Team logos
  const iplIcons: Record<string, string> = {
    "MI": "ipl/mi.png",
    "CSK": "ipl/csk.png",
    "RCB": "ipl/rcb.png",
    "KKR": "ipl/kkr.png",
    "RR": "ipl/rr.png",
    "SRH": "ipl/srh.png",
    "PBKS": "ipl/pk.png",
    "GT": "ipl/gt.png",
    "LSG": "ipl/lsg.png",
    "DC": "ipl/dc.png",
  };

  // Role icons
  const roleIcons: Record<string, string> = {
    "Batsman": "roles/batsman.png",
    "Bowler": "roles/bowler.png",
    "All-Rounder": "roles/all-rounder.png",
    "Wicket-Keeper": "roles/wicket-keeper.png",
  };

  // Format icons
  const formatIcons: Record<string, string> = {
    "Played IPL": "formats/ipl.jpg",
    "Played ODI": "formats/odi.png",
    "Played Test": "formats/test.jpg",
    "Played T20I": "formats/t20.jpg",
    "Played 100+ ODIs": "formats/100-odi.png",
    "Played 100+ T20s": "formats/100-t20.png",
    "Played 100+ Tests": "formats/100-test.png",
  };

  // Bowling style icons
  const bowlingIcons: Record<string, string> = {
    "Right-Arm Fast": "bowling/right-arm-fast.png",
    "Left-Arm Fast": "bowling/left-arm-fast.png",
    "Off Spinner": "bowling/off-spinner.svg",
    "Leg Spinner": "bowling/leg-spinner.svg",
  };

  // Batting hand icons
  const battingIcons: Record<string, string> = {
    "Right-Hand Batsman": "batting/right-hand.svg",
    "Left-Hand Batsman": "batting/left-hand.svg",
  };

  // World Cup icons
  const worldCupIcons: Record<string, string> = {
    "World Cup Century": "worldcup/century.svg",
    "WC Wickets": "worldcup/wickets.svg",
  };

  // Check all mappings
  if (countryIcons[label]) return `${ICON_BASE_PATH}/${countryIcons[label]}`;
  if (iplIcons[label]) return `${ICON_BASE_PATH}/${iplIcons[label]}`;
  if (roleIcons[label]) return `${ICON_BASE_PATH}/${roleIcons[label]}`;
  if (formatIcons[label]) return `${ICON_BASE_PATH}/${formatIcons[label]}`;
  if (bowlingIcons[label]) return `${ICON_BASE_PATH}/${bowlingIcons[label]}`;
  if (battingIcons[label]) return `${ICON_BASE_PATH}/${battingIcons[label]}`;
  if (worldCupIcons[label]) return `${ICON_BASE_PATH}/${worldCupIcons[label]}`;

  // Fallback icon for unknown rules
  return `${ICON_BASE_PATH}/fallback.svg`;
};

/**
 * Determines if a rule should show text label below icon
 */
export const shouldShowLabel = (ruleLabel: string): boolean => {
  return true;
};
