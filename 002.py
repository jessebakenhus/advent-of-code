def distance(program: str) -> int:

    colors = "roygbv"
    pos = 0
    total = 0

    for current in program.strip():
        index = colors.index(current)
        distance = (index - pos) % 6 or 6
        total += distance
        pos = index

    return total

input = "vobroyyyrrvyyyyyorvbyrobrvyyvryybyvyrrvvbovorvvobvbvyvyryrvbyyyyvyvbyvrovoobvvvyooyrvbyrvyoyooyyyvobryyrbyrybyobyvboryvrobyyvoooyyvvvoorovrbryrroryyrroyyyybovbovboorvovvrbvrybryyvbyoovrybrryvryvyrbyvybvovrorbrvyvyvbvyrrybyvvbrbrvryyybyobbvyryorvooybvrvybyyyryvbbrbyvvyryrvbovrrbobyrbrbvbvyrobyyvyrorbrbbybvbyobrbyryvyyyrovyvrrrvvyboyrbvyrvbryrrrrbbrvbrvyrryrorrbyyrroovybryvvbyobyyyyboyrvvyooboooyyybbbyyyvobyrrbrorrrrrryoyvbyvbyrvrvrvyoyvvvyvbyvbyorrvvybyyvbyvoryrvbrvrbvvbovrbrvoybbbvovboovyrvrvobyvoorybyvybbyyvryryvyryrrvorbyrobrvbvyybyvyryvvyvyvrybyrybbyyorbvryrbyrbyyorbvvyrvyyvyvyryrvorrorvyrrvyrrbvvvvrovyoyoybrryrbrryyryrbvyvbyyyvybrroyyoyrrborroyyrbrovvvroboybvryryvvobbvbvyovorvrbyvvyyvyvoobroyyyvyovyyrbobvyrooroyvyvbyoboovyyvrbvyvyyrryroybrybooybbyyvyvyoyybvryybvobobyyoryyryrryyoooorrvvbyybyyobyvvrrorrvyboorrooyovyyvyybrvryyvobborrroboyvyvvrrvrorbroryyrvyyrybyryvrryoryoybyyybrbvyryryvbrbovrovrvyroorobyvvvooybyvrvrbyrbyvbvybvrbroyrvvrbyrryrrbrrvyrvyryyyvrroyvbryovvvvoryrryobyorrybyrbryrbyryyyoryvovvorrrvvyryrovvoyyoorrvyyoybrvyvrvyyrorbyvvovrvryryb"

print(distance(input))

def rearrange(program: str) -> str:

    colors = "roygbv"
    cnt = [program.count(c) for c in colors]
    pos = 0
    result = []

    for _ in range(sum(cnt)):

        best_d = 0
        best_c = 0

        for c in range(6):

            if cnt[c] > 0:
                d = ((c - pos) % 6) or 6

                if d > best_d:
                    best_d = d
                    best_c = c

        result.append(colors[best_c])
        cnt[best_c] -= 1
        pos = best_c

    return "".join(result)

print(rearrange(input))
print(distance(rearrange(input)))
