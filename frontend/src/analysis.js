// Turns the /analyse response into what the screen shows. No React here, so it can be tested.
export function toViewModel(data) {
  const risks = data.risk_assessments || [];
  const items = (data.recognised_permissions || []).map((info) => {
    const risk = risks.find((entry) => entry.name === info.name);
    return {
      id: risk?.permission || info.name,
      name: info.name,
      level: risk?.risk_level || 'Unknown',
      description: info.description,
      reason: risk?.reason,
      possibleUse: info.possible_use,
      concern: info.privacy_concern,
      advice: info.user_advice,
      source: info.source,
    };
  });

  return {
    items,
    unknown: data.unknown_permissions || [],
    combinations: data.combination_analysis || [],
    uncertainty: data.uncertainty || '',
    highCount: items.filter((item) => item.level === 'High').length,
  };
}
